import sys
import os
import csv
import logging
import json
import numpy as np
import re
import h5py
import shutil   
from datetime import datetime
import csv



import scipy.io as sio

sys.path.append('..')



def add_to_csv(file_path, values):
    with open(file_path, 'a', newline='') as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(values)

# read data from mat file and return a list of dictionaries represents the data
def read_mat_file(file_path,subdir=""):
    # Load the .mat file
    mat = sio.loadmat(subdir + file_path)

    # Get the keys of the .mat file
    keys = mat.keys()

    # Remove meta keys
    keys = [key for key in keys if not key.startswith('__')]

    # create a dictionary for each key in keys and mat[key] as the value
    data_dicts = [mat[key] for key in keys]
        
    return keys, data_dicts

def convert_npy_to_mat(filenames, save_path, folder):
    """
    Converts .npy files to .mat files for a list of filenames.

    :param filenames: List of filenames (without extension).
    :param save_path: Base directory where files are stored.
    :param folder: Subfolder containing the .npy files.
    """
    for filename in filenames:
        arr = read_npy_file(os.path.join(save_path, folder), f'{filename}.npy')
        mat_dir = os.path.join(save_path, folder, 'mat_files')
        os.makedirs(mat_dir, exist_ok=True)
        output_path = os.path.join(mat_dir, f'{filename}.mat')
        sio.savemat(output_path, {'array': arr})

def split_folder(path, fname,folders_num,substring='ZERNIKE'):
    # Define the source folder and the target folders
    source_folder = path + fname
    for i in range(folders_num):
        os.makedirs(path + fname + str(i+1), exist_ok=True)


    # Get a list of files in the source folder
    files = [f for f in os.listdir(source_folder) if os.path.isfile(os.path.join(source_folder, f)) and substring in f]

    # Split the files into 3 parts
    folders = [path + fname + str(i+1) for i in range(folders_num)]
    for idx, file in enumerate(files):
        target_folder = folders[idx % folders_num]
        shutil.move(os.path.join(source_folder, file), os.path.join(target_folder, file))
        print(file + " moved to " + target_folder)
    print(f"Files have been evenly distributed into new folders.")

def change_harddrive_name(path, new_disk):
    """
    Change the hard drive name in the given path to a new disk.
    """
    return new_disk + ':' + path.split(':')[1]

def get_list_of_directories(directory):
    dir_list = []
    for file in os.listdir(directory):
        if os.path.isdir(os.path.join(directory, file)):
            dir_list.append(file)
    return dir_list

def get_list_of_files(directory, extension):
    file_list = []
    for file in os.listdir(directory):
        if extension == "":
            if os.path.isdir(os.path.join(directory, file)):
                file_list.append(file)
        elif file.endswith(extension):
            file_name = os.path.splitext(file)[0]
            file_list.append(file_name)
    return file_list

try:
    import tensorflow as tf
    def read_from_tfrecord(file_path):
        '''
        Code from Jacob to recover numpy array from local tfrecord file
        '''
        def parse_example(example_proto):
            example = tf.io.parse_single_example(example_proto, feature_description)
            return example

        dataset = tf.data.TFRecordDataset(file_path)

        feature_description = {
            'data': tf.io.FixedLenFeature([], tf.string),
            'ground_truth': tf.io.FixedLenFeature([], tf.string),
        }

        dataset = dataset.map(parse_example)

        x_array = []
        y_array = []
        for example in dataset:
            recovered_tensor = tf.io.parse_tensor(example['data'], out_type=tf.uint16)
            x_array.append(recovered_tensor)
            recovered_gd = tf.io.parse_tensor(example['ground_truth'], out_type=tf.uint8)
            y_array.append(recovered_gd)

        return np.array(x_array), np.array(y_array)
except ImportError:
    print("TensorFlow is not installed. Skipping TFRecord reading functionality.")

def read_csv_to_list_of_dicts(filename,subdir=""):
    result_list = []

    with open("{0}{1}.csv".format(subdir, filename), 'r') as csvfile:
        csvreader = csv.reader(csvfile)
        headers = next(csvreader)  # Read the first row as headers

        for data_row in csvreader:
            data_dict = {}
            for header, value in zip(headers, data_row):
                data_dict[header] = value
            result_list.append(data_dict)

    return result_list
# data is a dictionary and the function replaces the values in the csv file with the values in the dictionary according to the keys exist in the data.
# the function changes the values in the line number that its first value equals to 'exp_num'
def update_csv_file(filename, exp_num, data=[], subdir=""):
    details, headers = read_line_with_exp_num_to_dict(filename, subdir, exp_num)
    for key, value in data.items():
        if key in details:
            details[key] = value
        else:
            print ("Key {0} does not exist in details".format(key))
    
    details["last_update"] = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    
    with open("{0}{1}.csv".format(subdir, filename), 'a', newline='', encoding='utf-8') as csvfile:
        csvwriter = csv.writer(csvfile)
        # headers = next(csvwriter)  # Read the first row as headers
        # csvwriter.writerow(headers)  # Write the headers back to the file
        for data_row in csvwriter:
            if float(data_row[0]) == exp_num:
                csvwriter.writerow(details.values())

# a function that read data from csv file and return a dictionary represents the data in 'line_number' line
def read_specific_line_to_dict(filename, subdir="", line_number=1):
    result_dict = {}

    with open("{0}{1}.csv".format(subdir, filename), 'r') as csvfile:
        csvreader = csv.reader(csvfile)
        headers = next(csvreader)  # Read the first row as headers

        if line_number < 0:
            raise ValueError("Line number should be greater than or equal to 1")

        for _ in range(line_number ):
            next(csvreader)  # Skip lines until the desired line

        data_row = next(csvreader)  # Read the desired line data

        for header, value in zip(headers, data_row):
            result_dict[header] = value

    return result_dict

# a function that read data from csv file and return a dictionary represents the data in the line which starts with a number 'exp_num' recieved as an input
def read_line_with_grp_num_to_dict(filename, subdir="", grp_num=1):
    result_dict = {}

    with open("{0}{1}.csv".format(subdir, filename), 'r') as csvfile:
        csvreader = csv.reader(csvfile)
        headers = next(csvreader)  # Read the first row as headers

        for data_row in csvreader:
            if data_row[0] == grp_num:
                for header, value in zip(headers, data_row):
                    result_dict[header] = value
                break

    return result_dict, headers

def read_last_line_to_dict(filename, subdir=""):
    result_dict = {}
    with open("{0}{1}.csv".format(subdir, filename), 'r') as csvfile:
        csvreader = csv.reader(csvfile)
        headers = next(csvreader)
        last_row = None  # Initialize last_row
        for data_row in csvreader:
            last_row = data_row  # Store the last row read
            # pass
        for header, value in zip(headers, last_row):
            result_dict[header] = value
    return result_dict, headers
        

def read_numeric_data_from_files(filename,subdir="",indx=0, ext='.csv'):
    state = np.genfromtxt( "{1}{0}{2}".format(filename, subdir, ext), delimiter=",", dtype=np.float32)
    # state = state.flatten()
    return state
        


def read_from_log(file_path, filename, patterns):
    # Open the file and read its contents
    with open("{0}{1}".format(file_path, filename), "r",encoding="utf-8") as f:
        contents = f.read()

    # Use the findall function from the re module to extract the number from the matching line
    matches_list = []
    for pattern in patterns:
        matches_list.append( re.findall(r"{0}".format(pattern), contents))
   
    return matches_list
    # # Print the extracted number(s)
    # for match in matches:
    #     print(match)
        
def normalize_values_2d(data):
    mx = max(map(max, data))
    mn = min(map(min, data))
    return data/(mx - mn) - mn/(mx - mn)

def normalize_values_1d(data):
    mx = max( data)
    mn = min( data)
    return data/(mx - mn) - mn/(mx - mn)


# def save_as_image(data, config, filename,subdir="",pixel_size=1):
#     if pixel_size > 1:
#         big_pixels = torch.repeat_interleave(data,pixel_size,0)
#         big_pixels = (torch.repeat_interleave(big_pixels, pixel_size, 1) + 1)/2.0
#     else:
#         big_pixels = data
#     save_image(normalize_values(big_pixels),'weights/{0}/fc{1}/epoch{2}.png'.format(config["experiment"], config["layer"], config["iter_num"]))

def get_folder_names(path, to_remove=[]):
    folder_names = [folder for folder in os.listdir(path) if os.path.isdir(os.path.join(path, folder))]
    for fname in to_remove:
        if folder_names:
            folder_names.remove(fname)
    return folder_names

# def write_to_csv_files(filename,data,batch_size=1):
#     with open(filename, 'w', encoding='UTF8') as csvfile:
#         writer = csv.writer(csvfile,lineterminator='\n')
#         writer.writerow(data)

# def open_phase(path,filename, width):
#     phase = read_signal_from_files(path + "Phase_" + filename)
#     trans = []
#     k = 0
#     for i in range(1, width):
#         if np.abs(phase[i - 1] - phase[i]) > 0.5:
#             trans.appand(i)
#             k += 1
#     return phase, k

# def open_target(path,filename,width):
#     state = read_data_from_files(path + "TargetAmp_" + filename)
#     return state

def get_proj(argv):
    js, _ = read_json_file("config.json")
    if len(argv) > 1:
        proj_num = find_dictionary_index(js, argv[1], "project")
    
        if proj_num < 0:
            print("cannot find folder")
            sys.exit(-1)
    else:
        proj_num = 0

def get_proj_and_exp_nums(js, argv):
    if len(argv) > 1:
        proj_num = find_dictionary_index(js, argv[1], "project")
    
        if proj_num < 0:
            print("cannot find folder")
            sys.exit(-1)
    else:
        proj_num = 0
    
    if len(argv) > 2:
        exp_num = int(argv[2])
    else:
        if js[proj_num]["next"] > js[proj_num]["last"]:
            exp_num = js[proj_num]["next"] - 1
        else:
            exp_num = js[proj_num]["next"]
    
    return proj_num, exp_num 

def read_configurations(proj_indx, exp_num=1,read_path="", is_simulation=True):
    params, subdir = read_dict_config_files("params.json", subdir=read_path, exp_num=exp_num, indx=proj_indx)
    # if params["is_geo"]:
    geo_details, _ = read_dict_config_files("geometry.json", subdir=read_path, exp_num=exp_num, indx=proj_indx, field=-1)
    # else:
        # geo_details = []
    config, config_str = read_json_file("config.json", subdir, coma_to="_")
    analys, _ = read_dict_config_files("analysis.json",read_path, exp_num=exp_num, indx=proj_indx)
    # labels, _ = read_dict_config_files("labels.json",read_path, exp_num=exp_num, indx=proj_indx, field=-1)
    if is_simulation:
        monitors, _ = read_dict_config_files("monitors.json", read_path, exp_num=exp_num, indx=proj_indx, field=-1)
        sources, _ = read_json_file("sources.json", subdir=read_path)
        pml, _ = read_dict_config_files("pml.json", read_path, exp_num=exp_num, indx=proj_indx, field=-1)
        pml = pml[0]
    else:
        monitors, _ = read_dict_config_files("cameras.json", read_path, exp_num=exp_num, indx=proj_indx, field=-1) 
        sources = []
        if params["active_stages"]:
            pml, _ = read_dict_config_files("stages.json", read_path, exp_num=exp_num, indx=proj_indx, field=-1)
        else:
            pml = []
        
    config = config[0]
    config_str = config_str[0]
    return config_str, subdir, config, params, geo_details, monitors, sources, analys, pml

def get_exp_path(subdir, exp_num=0):
    date = find_file_folder(subdir,"exp{0}".format(exp_num))
    return "{0}/{2}/exp{1}/".format(subdir,exp_num,date)
            

def read_dict_data_files(filename,subdir="data/",indx=0, ext='.csv',short=False):
    js, name = read_json_file(subdir + filename,-1)
    if short:
        name =  get_exp_path(subdir + js[indx]["project"], exp_num=js[indx]["next"])
    return read_numeric_data_from_files(name + ext), name

def read_dict_config_files(filename,subdir="",folder="data/",indx=0,exp_num=-1,field=0):
    js, name = read_json_file("config.json",subdir,-1)
    if exp_num<0:
        path = get_exp_path(subdir + folder + js[indx]["project"], exp_num=js[indx]["next"])
    else:
        path = get_exp_path(subdir + folder + js[indx]["project"], exp_num)
    data, st = read_json_file(filename, path, False, "\n")
    # if add_readme:
    #     save_string("readme",st[field], path)
    if field < 0:
        return data, path
    else:
        return data[field], path

def read_json_file(filename, subdir = "",vals_only=True,coma_to="/", s_num_diff=0):
    with open(subdir  + filename,'r') as config_file:
        data = config_file.read()
        js = json.loads(data)
        filenames = []

        for j in js:
            if(vals_only):
                filenames.append(str(j.values()).replace("'", "").replace(",", coma_to).replace("[", "").replace("]", "").replace(" ","").replace("dict_values","").replace("(","").replace(")",""))
            else:
                filenames.append( str(j).replace("'","").replace(":","=").replace(",",coma_to).replace("{","").replace("}","").replace(" ",""))
    return js, filenames

def read_simulation_data(filename, subdir = "", data_type = 'time',file_format = 'mat',is_complex = False):
            # open mat file and plot with imshow
    if file_format == "mat":
        keys, data = read_mat_file(subdir + filename + ".mat")
    else:
        keys, data = read_h5_file(subdir + filename + ".h5",is_complex=is_complex)
    # find the index of 'E' in the keys
    if data_type == 'index':
        indx = keys.index('index_y')
        result = np.transpose(np.squeeze(data[indx][:,:]),(1,0))
        min_x = np.min(data[2])*1e6
        max_x = np.max(data[2])*1e6
        min_y = np.min(data[3])*1e6
        max_y = np.max(data[3])*1e6  
   
    elif data_type == 'time':
        indx = keys.index('E')
        result = np.squeeze(data[indx][:,:,:,:,1])
        min_x = np.min(data[0])*1e15
        max_x = np.max(data[0])*1e15
        min_y = np.min(data[2])*1e6
        max_y = np.max(data[2])*1e6
      
    elif data_type == 'freq':
        indx = keys.index('E')
        result = np.squeeze(data[indx][:,:,:,:,1])
        min_x = np.min(data[0])*1e15
        max_x = np.max(data[0])*1e15
        min_y = np.min(data[2])*1e6
        max_y = np.max(data[2])*1e6
       
    elif data_type == 'far':
        indx = keys.index('E')
        result = np.squeeze(data[indx][:,:])
        min_x = 0
        max_x = result.shape[1]
        min_y = np.min(data[2])*1e6
        max_y = np.max(data[2])*1e6
       
    elif data_type == 'extra':
        indx = keys.index('E')
        result = np.squeeze(data[indx])
        min_x = 0
        max_x = result.shape[1]
        indx = keys.index('y')
        if len(data[indx].shape)>1:
            min_y = np.min(data[indx])*1e6
            max_y = np.max(data[indx])*1e6
        else:
            min_y = 0
            max_y = result.shape[0]
     
    else:
        print("action_info is not recognized")
        return           
    return result, min_x, max_x, min_y, max_y

def read_npy_file( file_name: str, file_path: str,shape=(), use_mmap: bool = False,dtype=np.uint8) -> np.ndarray:
    """
    Opens a .npy file given the file path and filename.

    Parameters:
    - file_path (str): The directory path where the .npy file is located.
    - file_name (str): The name of the .npy file (including the .npy extension).

    Returns:
    - data: The data loaded from the .npy file.
    """
    # Construct the full file path
    full_path = os.path.join(file_path, file_name)
    
    # Check if the file exists
    if not os.path.isfile(full_path):
        raise FileNotFoundError(f"The file {full_path} does not exist.")
    
    # Load the .npy file
    try:
        if use_mmap:
            data = np.memmap(full_path, mode='r', dtype=dtype,shape=shape)
        else:
            if shape:
                data = np.reshape(np.load(full_path), shape)
            else:
                data = np.load(full_path)
        return data
    except Exception as e:
        raise IOError(f"An error occurred while loading the file: {e}")

# Example usage:
# data = open_npy_file("/path/to/directory", "file.npy")
# print(data)

def read_h5_file(filename, subdir = "",required_main_paths = [],is_complex = False):
    # real_part = []
    # imag_part = []
    data = []
    names = []
    
    main_paths = []
    sub_paths_list = []
    
    with h5py.File(subdir + filename, 'r') as file:
        for key, item in file.items():
            main_paths.append(key)
            sub_paths_list.append([])
            for sub_key, sub_item in item.items():
                sub_paths_list[-1].append(sub_key)
                path = f"/{key}/{sub_key}"
                print(f"Dataset: {path}")
                
        for main_path, sub_paths, indx in zip(main_paths, sub_paths_list, range(len(main_paths))): 
            if required_main_paths and not main_path in required_main_paths:
                continue        
            data.append([])
            names.append([])
            if is_complex:
                tmp_data = file['{0}/{1}/real'.format(main_path,sub_paths[0])]
            else:
                tmp_data  = file['{0}/{1}'.format(main_path,sub_paths[0])]
            
            data_shape = tmp_data.shape
            # Create a slicer based on the number of dimensions
            slicer = (slice(None),) * len(data_shape)  # Creates a tuple of slice(None) repeated for each dimension

            for sub in sub_paths:

                if is_complex:
                    real_part = file['{0}/{1}/real'.format(main_path,sub)][slicer]
                    imag_part = file['{0}/{1}/imag'.format(main_path,sub)][slicer]
                    data[indx].append(real_part + 1j*imag_part)
                else:
                    data[indx].append(file['{0}/{1}'.format(main_path,sub)][slicer])
                
                names[indx].append('{0}/{1}'.format(main_path,sub))
        
    return data, names

def save_h5_file(filename, exps_data, subdir = "", main_paths = ["all"],sub_paths_list = [["E", "x", "y", "z", "t", "f"]],is_complex = False):
    directory = os.path.dirname(subdir + filename)
    if not os.path.exists(directory):
        os.makedirs(directory)
    with h5py.File(subdir + filename, 'w') as file:
        for data, main_path, sub_paths in zip(exps_data, main_paths, sub_paths_list):
            indx = 0
            for sub in sub_paths:
                if is_complex:
                    file.create_dataset(main_path + '/' + sub + '/real', data=np.real(data[indx]) )
                    file.create_dataset(main_path + '/' + sub + '/imag', data=np.imag(data[indx]) )
                else:
                    file.create_dataset(main_path + '/' + sub, data=data[indx])
                indx += 1

def read_txt_file(filename, subdir = "",vals_only=True):
    with open(subdir  + filename,'r') as config_file:
        data = config_file.read()
        return data
    
def save_json_file(filename, js,subdir=""):
    with open(subdir + filename,'w') as config_file:
        json.dump(js,config_file,indent=4)

def save_data_to_file(data, config_str, filename,subdir=""):
    np.savetxt( "{1}{0}{2}.csv".format(filename, subdir,config_str),np.transpose(data),delimiter=',')

def save_string(filename,details,subdir=""):
    with open("{1}{0}.json".format(filename, subdir),"w") as readme:
        n = readme.write(details)
        readme.close()

def parse_numbers_from_strings(string_list):
    numbers = []
    for s in string_list:
        numbers.append(int(parse_numbers_from_string(s)[0]))
    return numbers
    
def parse_numbers_from_string(s):
    return re.findall(r'\d+', s)
      
def find_dictionary_index(data, to_find ,key = "name"):
    for i, item in enumerate(data):
        name = item[key]
        if to_find in name:
            return i
    
    return -1

def contains_space_between_characters(s):
    for i in range(1, len(s) - 1):  # Start from 1 and end at len(s) - 1 to avoid index out of range
        if s[i] == ' ' and s[i-1] != ' ' and s[i+1] != ' ':
            return True
    return False

def input_fix_type(val):
    print("value {0}".format(val))
    if val.replace('-', '1').isnumeric():
        new_val = int(val)
    elif val.replace('.', '1').replace('e','1').replace('-', '1').isnumeric():
        new_val = float(val)
    elif val and (val[0] == "[" or val[0] == "{" or val.replace('.', '1').replace('e','1').replace('-', '1').replace(' ','1').isnumeric()):
        if val[0] =="[":
            vals = val.replace("[","").replace("]","").split(",")
        elif val[0] == "{":
            vals = val.replace("} {",",").replace("{","").replace("}","").split(",")
        else:
            vals = val.replace("[","").replace("]","").split(" ")
        new_val = []
        for v in vals:
            new_val.append(input_fix_type(v))
    
    elif val == 'true':
        new_val = True
    elif val == 'false':
        new_val = False
    else:
        new_val = val
    return new_val

def get_number_from_string(input_string):
    number = ''
    remainder = ''

    for char in input_string:
        if char.isdigit():
            number += char
        else:
            remainder += char

    return int(number)


def split_list(L, max_len):
    """
    Splits a list L into a list of lists LL, where the maximum length of a sublist in LL is max_len.
    
    :param L: The list to be split.
    :param max_len: The maximum length of each sublist.
    :return: A list of lists LL with each sublist having a maximum length of max_len.
    """
    LL = [L[i:i + max_len] for i in range(0, len(L), max_len)]
    return LL

def generate_file_list(path, uni_path=""):
    file_list = os.listdir(path + uni_path)
    if uni_path:
        path_files = []
        for file in file_list:
            path_files.append(uni_path + file)
        return path_files
    else:
        return file_list
        
def zero_padding1D(original_array, new_shape, centrlized = False ):
    # Create a new zero-filled array of the desired size
    new_array = np.zeros(new_shape, dtype=original_array.dtype)

    # Calculate the padding needed on both sides (top, bottom, left, right)
    pad_left = (new_shape - original_array.shape[0]) // 2
    pad_right = new_shape - original_array.shape[0] - pad_left

    # Copy the original array into the center of the new array
    new_array[pad_left:pad_left + original_array.shape[0]] = original_array
    if centrlized:
        # Calculate the column sums using np.sum with axis=0
        column_sums = np.sum(new_array)

        # Find the index of the maximum sum
        max_sum_index = np.argmax(column_sums)
        
        # Calculate the number of positions to shift
        num_positions_to_shift = new_shape // 2 - max_sum_index

        # Shift the columns to make the maximum column centered
        new_array = np.roll(new_array, num_positions_to_shift)
    
    
    return new_array

def zero_padding(original_array, new_shape, y_centrlized = False, x_centrlized = False):
    # Create a new zero-filled array of the desired size
    new_array = np.zeros(new_shape, dtype=original_array.dtype)

    # Calculate the padding needed on both sides (top, bottom, left, right)
    pad_top = (new_shape[0] - original_array.shape[0]) // 2
    pad_bottom = new_shape[0] - original_array.shape[0] - pad_top
    pad_left = (new_shape[1] - original_array.shape[1]) // 2
    pad_right = new_shape[1] - original_array.shape[1] - pad_left

    # Copy the original array into the center of the new array
    new_array[pad_top:pad_top + original_array.shape[0], pad_left:pad_left+original_array.shape[1]] = original_array
    if x_centrlized:
        # Calculate the column sums using np.sum with axis=0
        column_sums = np.sum(new_array, axis=0)

        # Find the index of the maximum sum
        max_sum_index = np.argmax(column_sums)
        
        # Calculate the number of positions to shift
        num_positions_to_shift = new_shape[1] // 2 - max_sum_index

        # Shift the columns to make the maximum column centered
        new_array = np.roll(new_array, num_positions_to_shift, axis=1)
    
    if y_centrlized:
        # Calculate the row sums using np.sum with axis=0
        row_sums = np.sum(new_array, axis=1)

        # Find the index of the maximum sum
        max_sum_index = np.argmax(row_sums)
        
        # Calculate the number of positions to shift
        num_positions_to_shift = new_shape[0] // 2 - max_sum_index

        # Shift the row to make the maximum column centered
        new_array = np.roll(new_array, num_positions_to_shift, axis=0)
    
    return new_array

def copy_experiment(proj_name, exp_num1, exp_num2, read_path):
    source = get_exp_path( "{1}/data/{0}".format(proj_name,read_path), exp_num1)
    destination = get_exp_path( "{1}/data/{0}".format(proj_name,read_path), exp_num2)

    # Make sure the destination exists
    os.makedirs(destination, exist_ok=True)

    # Copy each file in the source directory to the destination directory
    for item in os.listdir(source):
        s_path = os.path.join(source, item)
        d_path = os.path.join(destination, item)
        if os.path.isfile(s_path):
            shutil.copy2(s_path, d_path) 

def remove_duplicates_and_indices(lst):
    seen = {}  # Dictionary to track first occurrence of each element
    unique_list = []  # List to store unique elements
    indices_of_duplicates = np.array(len(lst) * [0])  # List to store indices of duplicates

    for index, value in enumerate(lst):
        if value not in seen:
            seen[value] = index
            unique_list.append(value)
            indices_of_duplicates[index] = index
        else:
            for  i, v in enumerate(unique_list):
                if v == value:
                    indices_of_duplicates[index] = i
                    break

    return unique_list, indices_of_duplicates


def find_file_folder(path, filename):
    for root, dirs, files in os.walk(path):
        if filename in files:
            return os.path.basename(root)
        if filename in dirs:
            return os.path.basename(root)
    return "" 

def fix_data(data, offset=4):
    """
    Fix the data by shifting all rows starting from row 1 by offset*row_num.
    :param data: The input data array.
    :param offset: The offset to be applied.
    :return: The fixed data array.
    """
    fixed_data = np.copy(data)
    # if offset > 0:
    for i in range(1, data.shape[0]):
        fixed_data[i] = np.roll(fixed_data[i], -offset * i )
    return fixed_data

# Insert the current date into a path at a folder_name position after the nth slash
def copy_folder_to_date_folder(path, folder_name):
    # Get the current date as a string in the format YYYY-MM-DD
    current_date = datetime.now().strftime('%Y-%m-%d')

    # Create the full path to the folder that needs to be copied
    folder_to_copy = os.path.join(path, folder_name)

    # Create the new path with the date folder inside the path
    new_folder_path = os.path.join(path, current_date)

    # Create the new date folder
    os.makedirs(new_folder_path, exist_ok=True)

    
    if folder_name == "all":
        # List all items in the directory
        for item in os.listdir(path):
            item_path = os.path.join(path, item)
            
            # Only copy directories (folders)
            if os.path.isdir(item_path) and item[0] > '9' and item != 'groups':
                destination_path = os.path.join(new_folder_path, item)
                shutil.copytree(item_path, destination_path)
                print(f"Copied '{item}' to '{destination_path}'")
                shutil.rmtree(item_path)
                print(f"Removed '{item}' from '{path}'")
    else:

        # Ensure the folder to copy exists
        if not os.path.exists(folder_to_copy) or not os.path.isdir(folder_to_copy):
            raise ValueError(f"The folder '{folder_name}' does not exist in the given path.")
        # Define the destination path where the folder will be copied
        destination_path = os.path.join(new_folder_path, folder_name)

        # Copy the folder and its contents to the new location
        shutil.copytree(folder_to_copy, destination_path)
        shutil.rmtree(folder_to_copy)

        print(f"Copied '{folder_name}' to '{destination_path}'")
    return destination_path

def convert16bit_to_8bit(img16):
    """
    Convert a 16-bit image (numpy array) to 8-bit.
    Handles arbitrary intensity range.
    """
    img16 = img16.astype(np.float32)
    # Optionally: clip to avoid outliers
    min_val, max_val = img16.min(), img16.max()
    # Prevent division by zero
    if max_val == min_val:
        return np.zeros_like(img16, dtype=np.uint8)
    img8 = 255 * (img16 - min_val) / (max_val - min_val)
    return img8.astype(np.uint8)

# # Example usage:
# path = "/home/user/documents/project"
# n = 3
# new_path = insert_date_into_path(path, name)
# print(new_path)



# def save_data_to_files(data, config, filename,subdir=""):
#     if config["quant_mode"] == 1:
#         write_to_files(
#             "data/{1}{0}.csv".format(filename,subdir),
#             data[0].detach().cpu().numpy())
#         level_type = 'quant'
#     elif config["quant_mode"] == 0:
#         write_to_files("data/{1}{0}.csv".format(filename,subdir),
#                         data[0].detach().cpu().numpy())
#         level_type = 'kinoform'
#     else:
#         write_to_files(
#             "data/{1}phase_{0}.csv".format(filename,subdir),
#             data[0].detach().cpu().numpy())
#         level_type = 'kinoquant'
#     return level_type

    # save_weights_as_image(model.iters_num, level_type, model.fc1, 1)
    # save_weights_as_image(model.iters_num, level_type, model.fc2, 2)
    # save_weights_as_image(model.iters_num, level_type, model.fc3, 3)
    # save_weights_as_image(model.iters_num, level_type, model.fc4, 4)
    # save_weights_as_image(model.iters_num, level_type, model.fc5, 5)
    # if (model.iters_num > 0):
    #     save_gradients_as_image(model.iters_num, level_type, fc_model.fc1, 1)
    #     save_gradients_as_image(model.iters_num, level_type, fc_model.fc2, 2)
    #     save_gradients_as_image(model.iters_num, level_type, fc_model.fc3, 3)
    #     save_gradients_as_image(model.iters_num, level_type, fc_model.fc4, 4)
    #     save_gradients_as_image(model.iters_num, level_type, fc_model.fc5, 5)



    # if to_remove_data:
    #     if config["quant_mode"] == 1:
    #         try:
    #             os.remove("data/FC_basis{0}_res{1}_orders{2}_quant.csv".format(config["coeffs_num"],config["dim"],config["orders_num"] ))
    #             os.remove("data/FC_basis{0}_res{1}_orders{2}_quant_f.csv".format(config["coeffs_num"],config["dim"],config["orders_num"]))
    #         except:
    #             print("no file creating")
    #             filename = "data/FC_basis{0}_res{1}_orders{2}_quant.csv".format(config["coeffs_num"],config["dim"],config["orders_num"] )
    #             with open(filename, 'w', encoding='UTF8') as csvfile:
    #                 writer = csv.writer(csvfile, lineterminator='\n')
    #             filename = "data/FC_basis{0}_res{1}_orders{2}_quant_f.csv".format(config["coeffs_num"],config["dim"],config["orders_num"] )
    #             with open(filename, 'w', encoding='UTF8') as csvfile:
    #                 writer = csv.writer(csvfile, lineterminator='\n')
    #     elif config["quant_mode"] == 0:
    #         try:
    #             os.remove("data/FC_basis{0}_res{1}_orders{2}_kino.csv".format(config["coeffs_num"],config["dim"],config["orders_num"] ))
    #             os.remove("data/FC_basis{0}_res{1}_orders{2}_kino_f.csv".format(config["coeffs_num"],config["dim"],config["orders_num"] ))
    #         except:
    #             print("no file, creating")
    #             filename = "data/FC_basis{0}_res{1}_orders{2}_kino.csv".format(config["coeffs_num"],config["dim"],config["orders_num"] )
    #             with open(filename, 'w', encoding='UTF8') as csvfile:
    #                 writer = csv.writer(csvfile, lineterminator='\n')
    #             filename = "data/FC_basis{0}_res{1}_orders{2}_kino_f.csv".format(config["coeffs_num"],config["dim"],config["orders_num"] )
    #             with open(filename, 'w', encoding='UTF8') as csvfile:
    #                 writer = csv.writer(csvfile, lineterminator='\n')
    #     else:
    #         try:
    #             os.remove("data/FC_basis{0}_res{1}_orders{2}_kino_quant.csv".format(config["coeffs_num"],config["dim"],config["orders_num"] ))
    #             os.remove("data/FC_basis{0}_res{1}_orders{2}_kino_quant_f.csv".format(config["coeffs_num"],config["dim"],config["orders_num"] ))
    #         except:
    #             print("no file, creating")
    #             filename = "data/FC_basis{0}_res{1}_orders{2}_kino_quant.csv".format(config["coeffs_num"],config["dim"],config["orders_num"] )
    #             with open(filename, 'w', encoding='UTF8') as csvfile:
    #                 writer = csv.writer(csvfile, lineterminator='\n')
    #             filename = "data/FC_basis{0}_res{1}_orders{2}_kino_quant_f.csv".format(config["coeffs_num"],config["dim"],config["orders_num"] )
    #             with open(filename, 'w', encoding='UTF8') as csvfile:
    #                 writer = csv.writer(csvfile, lineterminator='\n')
