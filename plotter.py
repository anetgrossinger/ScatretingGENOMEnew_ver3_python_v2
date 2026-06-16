from matplotlib.figure import Figure
import numpy as np
import os
import sys

try:
    from Python import utils_data as dat
    from Python import utils_monitor as mon
    from Python import utils_functions as funcs
except Exception:
    # The ScatretingGENOME display helpers use only the lightweight show_all()
    # function below.  Keep this module importable even when the unrelated
    # project-specific Python.* utility package is not on sys.path.
    dat = mon = funcs = None

import matplotlib.pyplot as plt
try:
    import tkinter as tk
except Exception:
    tk = None
# import addcopyfighandler


def show_all():
    """Show all currently open matplotlib figures with a single blocking call."""
    plt.show()


def close_all():
    """Close all currently open matplotlib figures."""
    plt.close('all')


def gaussian_2d(x, y, A, x0, y0, sigma, offset):
    """2D Gaussian function."""
    return A * np.exp(-((x - x0)**2 / (2 * sigma**2) + (y - y0)**2 / (2 * sigma**2))) + offset

class Plotter:
    def __init__(self, project_name, subproject_num, exp_nums = [], wavelength = 532e-9, sampling_rate = 8082790454336083.0, file_format="mat",to_normalize=False):
        js, filenames = dat.read_json_file('config.json', project_name)
        self.subproject_details = js[subproject_num]
        self.selected_subproject = js[subproject_num]["project"]
        if len(exp_nums) == 0:
            if len(js[subproject_num]['to_save']) == 0:
                exp_nums = [0]
            else:
                exp_nums = js[subproject_num]['to_save']
        else:
            self.exp_nums = exp_nums
            
        self.file_format = file_format
        self.to_save = False
        self.read_path = js[subproject_num]['read_path']
        self.save_path = js[subproject_num]['save_path']
        self.figs = []
        self.sampling_rate = sampling_rate
        self.wavelength = wavelength
        self.to_normalize = to_normalize
        self.update_exp_path(exp_nums[0])
        
    def get_exp_path(self, exp_num=0):
        date = dat.find_file_folder("{0}/data/{1}".format(self.read_path,self.selected_subproject),"exp{0}".format(exp_num))
        return "{0}/data/{1}/{3}/exp{2}/".format(self.read_path,self.selected_subproject,exp_num,date)
            
    def update_exp_path(self, exp_num=0):
        self.exp_path = self.get_exp_path(exp_num)

        
    def plot_exp(self,data_type, filename, title="Experiment",dim=1, gap=1,min_indx=0,max_indx=-1,labels=[],plot_1D=False,on_top=-2,exp_indx = -1):
        # Get the experiment number
        exp_num =  self.exp_nums[exp_indx]
        # Get the action info

        # file_path = "{0}/data/{1}/exp{2}/{5}D/{3}/{4}.{6}".format(self.read_path,self.selected_subproject,exp_num,data_type, filename, dim,self.file_format)
        file_path = "{0}/{2}D/{1}/".format(self.exp_path,data_type, dim)
        to_plot, min_x, max_x, min_y, max_y = dat.read_simulation_data(filename, file_path, data_type)
        if data_type == 'index':
            title = f'{title}_permittivity'
        else:
            title = f'{title}_{data_type}'
            
        if on_top > -1:
            fig = self.figs[on_top]["fig"]
            subplot = fig.add_subplot(111) # (rows, cols, index)
            subplot.clear()
        else:
            fig = plt.figure(figsize = (5,4), dpi=100)
            subplot = fig.add_subplot(211)  # (rows, cols, index)
        c0 = 2.998e8
        if plot_1D:
            # need more data for phase fix
            if data_type == 'far':
                subplot.plot(abs(to_plot[min_indx:max_indx:gap])**2)
            else:
                subplot.plot(np.linspace(min_y,max_y,to_plot.shape[0]),abs(mon.sum_by_time(mon.add_phase_correction(to_plot[:,min_indx:max_indx:gap], c0 * gap / self.sampling_rate ,self.wavelength), 1, False))**2)
            subplot.set_xlabel('y (um)')
            subplot.set_ylabel('intergrated intensity')
        else:
            data = mon.add_phase_correction(to_plot[:,min_indx:max_indx:gap], c0 * gap / self.sampling_rate ,self.wavelength)
            cax = subplot.imshow(np.angle(data), cmap='jet',aspect='auto', interpolation='none',extent=[min_x,max_x,min_y,max_y])
          
            fig.colorbar(cax, ax=subplot)
            if len(labels) == 2:
                subplot.set_xlabel(labels[0])
                subplot.set_ylabel(labels[1])
            else:
                if int(dim) == 2:
                    subplot.set_xlabel('x (um)')
                    subplot.set_ylabel('y (um)')
                else:
                    subplot.set_xlabel('time (fs)')
                    subplot.set_ylabel('y (um)')
            
            subplot = fig.add_subplot(212)  # (rows, cols, index) 
            cax = subplot.imshow(abs(to_plot[:,min_indx:max_indx:gap])**2, cmap='jet',aspect='auto', interpolation='none',extent=[min_x,max_x,min_y,max_y])
            fig.colorbar(cax, ax=subplot)
            if len(labels) == 2:
                subplot.set_xlabel(labels[0])
                subplot.set_ylabel(labels[1])
            else:
                if int(dim) == 2:
                    subplot.set_xlabel('x (um)')
                    subplot.set_ylabel('y (um)')
                else:
                    subplot.set_xlabel('time (fs)')
                    subplot.set_ylabel('y (um)')
                     
        # add x and y labels
        subplot.set_title(title)
        self.figs.append({"fig" : fig, "name" : title})
        # plt.show()
        return fig
        
    def load_data(self, filepath):
        # Load data from the given filepath
        # This is a placeholder and should be replaced with actual data loading code
        data = np.loadtxt(filepath)
        return data

    def plot_1D(self, data,coords=[], title="1D Plot",labels=[]):
        fig = plt.figure(figsize = (5,4), dpi=100)
        subplot = fig.add_subplot(111) # or plt.gcf()
        if self.to_normalize:
            data = data / max(abs(data))
        if len(coords) == 0:
            subplot.plot(data)
        else:
            subplot.plot(coords, data)
        subplot.set_title(title)
        if len(labels) == 2:
            subplot.set_xlabel(labels[0])
            subplot.set_ylabel(labels[1])
        # plt.show()
        self.figs.append({"fig" : fig, "name" : title})
        return fig
    
    def plot_2D(self, data,coords_clamp=[], title="2D Plot",labels=[],cmap='jet',blobs=[],add_colorbar=True,log_scale=False):
        if self.to_normalize:
            data = data / max(abs(data))
        if log_scale:
            data = np.log1p(data)
        if type(data) == list:
            fig = plt.figure(figsize = (5,10), dpi=100)
            for i in range(len(data)):
                subplot = fig.add_subplot(len(data),1,i+1)
                if len(coords_clamp) == 0:
                    cax = subplot.imshow(data[i], cmap=cmap, aspect='auto', interpolation='none')
                else:
                    cax = subplot.imshow(data[i], cmap=cmap, aspect='auto', interpolation='none',extent= coords_clamp)
                if add_colorbar:
                    fig.colorbar(cax, ax=subplot)
                if type(title) == list:
                    subplot.set_title(title[i])
                else:
                    subplot.set_title = title
                if len(labels) == 2:
                    subplot.set_xlabel(labels[0])
                    subplot.set_ylabel(labels[1])
        else:
            fig = plt.figure(figsize = (5,4), dpi=100)
            subplot = fig.add_subplot(111)
            if len(coords_clamp) == 0:
                cax = subplot.imshow(data, cmap=cmap, aspect='auto', interpolation='none')
            else:
                cax = subplot.imshow(data, cmap=cmap, aspect='auto', interpolation='none',extent= coords_clamp)
            fig.colorbar(cax, ax=subplot)
            subplot.set_title(title)
            if len(blobs) > 0:
                for blob in blobs:
                    y, x, sigma = blob
                    # y = data.shape[0] - y  # Invert y coordinate for image display
                    # x = data.shape[1] - x  # Invert x coordinate for image display
                    r = sigma * 2
                    print(f'x = {x}, y = {y}, r = {r}')
                    circle = plt.Circle((x, y), r, color='red', linewidth=2, fill=False)
                    subplot.add_patch(circle)
 
            if len(labels) == 2:
                subplot.set_xlabel(labels[0])
                subplot.set_ylabel(labels[1])
                    
            self.figs.append({"fig" : fig, "name" : title})
            # plt.show()
        return fig
    
    def plot_2D_phase(self, data,coords_clamp=[], title="2D Plot",labels=[], wavelength=532e-9, dt=0, factor=1):
        c0 = 299792458
        if dt == 0:
            data = mon.add_phase_correction(data, c0 / factor / self.sampling_rate ,wavelength)
        else:
            data = mon.add_phase_correction(data, c0 / factor * dt, wavelength)
        fig = plt.figure(figsize = (5,4), dpi=100)
        subplot = fig.add_subplot(111)
        if len(coords_clamp) == 0:
            cax = subplot.imshow(np.angle(data), cmap='jet', aspect='auto', interpolation='none')
        else:
            cax = subplot.imshow(np.angle(data), cmap='jet', aspect='auto', interpolation='none',extent= coords_clamp)
        fig.colorbar(cax, ax=subplot)
        subplot.set_title(title)
        if len(labels) == 2:
            subplot.set_xlabel(labels[0])
            subplot.set_ylabel(labels[1])
        
        self.figs.append({"fig" : fig, "name" : title})
        # plt.show()
        return fig
    
    def plot_many_1D(self, data, coords=[], title="1D Plot",labels=[],legend=[]):
        '''
        data: list of 1D arrays
        coords: list of coordinate arrays corresponding to each data array
        the function plots all the arrays in the list on the same plot
        '''
        fig = plt.figure(figsize = (5,4), dpi=100)
        subplot = fig.add_subplot(111)
        max_val = 0
        if self.to_normalize:
            for d in data:
                if max(abs(d)) > max_val:
                    max_val =  max(abs(d))
                
        for d in data:
            if len(coords) == 0:
                if self.to_normalize:
                    subplot.plot(d/max_val)
                else:
                    subplot.plot(d)
            else:
                if self.to_normalize:
                    subplot.plot(coords, np.squeeze(d/max_val))
                else:
                    subplot.plot(coords, np.squeeze(d))
        subplot.set_title(title)
        plt.legend(legend)
        if len(labels) == 2:
            subplot.set_xlabel(labels[0])
            subplot.set_ylabel(labels[1])
        self.figs.append({"fig": fig, "name": title})
        # plt.show()
        return fig
    
    def plot_many_2D(self, data, dims, coords_clamp=[], title="",subtitles=[],labels=[],cmap='jet',blobs=[],step=1,first=0,add_colorbar=True,log_scale=False):
        '''
        data: list of 2D arrays
        coords_clamp: list of coordinate arrays corresponding to each data array
        the function plots all the arrays in the list on the same plot
        '''
        # fig = plt.figure(figsize = (5,4), dpi=100)
        #take care of the case that rows = 1
        rows, cols = dims

        fig, axs = plt.subplots(rows, cols, figsize=(10, 10))
        for i in range(rows):
            for j in range(cols):
                if len(data)>(i*cols+j)*step + first:
                    if self.to_normalize:
                        if type(data) == list:
                            data[(i*cols+j)*step + first] = data[(i*cols+j)*step + first] / max(abs(data[(i*cols+j)*step + first]))
                        else:
                            data[(i*cols+j)*step + first,:,:] = data[(i*cols+j)*step + first,:,:] / max(abs(data[(i*cols+j)*step + first,:,:]))
                    if log_scale:
                        if type(data) == list:
                            data[(i*cols+j)*step + first] = np.log1p(data[(i*cols+j)*step + first])
                        else:
                            data[(i*cols+j)*step + first,:,:] = np.log1p(data[(i*cols+j)*step + first,:,:])

                    if add_colorbar:
                        if len(coords_clamp) == 0:
                            if type(data) ==list:
                                fig.colorbar(axs[i, j].imshow(data[(i*cols+j)*step + first], cmap=cmap))
                            else:
                                fig.colorbar(axs[i, j].imshow(data[(i*cols+j)*step + first,:,:], cmap=cmap), ax=axs[i, j], shrink=0.8)
                            axs[i, j].axis('off')
                        elif len(coords_clamp) == 1:
                            if type(data) ==list:
                                fig.colorbar(axs[i, j].imshow(data[(i*cols+j)*step + first], cmap=cmap, extent=coords_clamp[0]))
                            else:
                                fig.colorbar(axs[i, j].imshow(data[(i*cols+j)*step + first,:,:], cmap=cmap, extent=coords_clamp[0]), ax=axs[i, j], shrink=0.8)
                        else:
                            if type(data) ==list:
                                fig.colorbar(axs[i, j].imshow(data[(i*cols+j)*step + first], cmap=cmap, extent=coords_clamp[(i*cols+j)*step + first]))
                            else:
                                axs[i, j].imshow(data[(i*cols+j)*step + first,:,:], cmap=cmap, extent=coords_clamp[(i*cols+j)*step + first])
                                fig.colorbar(axs[i, j].imshow(data[(i*cols+j)*step + first,:,:], cmap=cmap, extent=coords_clamp[0]), ax=axs[i, j], shrink=0.8)
                    else:
                        if len(coords_clamp) == 0:
                            if type(data) ==list:
                                axs[i, j].imshow(data[(i*cols+j)*step + first], cmap=cmap)
                            else:
                                axs[i, j].imshow(data[(i*cols+j)*step + first,:,:], cmap=cmap)
                            axs[i, j].axis('off')
                        elif len(coords_clamp) == 1:
                            if type(data) ==list:
                                axs[i, j].imshow(data[(i*cols+j)*step + first], cmap=cmap, extent=coords_clamp[0])
                            else:
                                axs[i, j].imshow(data[(i*cols+j)*step + first,:,:], cmap=cmap, extent=coords_clamp[0])
                        else:
                            if type(data) ==list:
                                axs[i, j].imshow(data[(i*cols+j)*step + first], cmap=cmap, extent=coords_clamp[(i*cols+j)*step + first])
                            else:
                                axs[i, j].imshow(data[(i*cols+j)*step + first,:,:], cmap=cmap, extent=coords_clamp[(i*cols+j)*step + first])

                    if len(subtitles)>0:
                        if len(subtitles) == 1:
                            subtitle = f"{subtitles[0]} {(i*cols+j)*step + first}"
                        else:
                            subtitle = subtitles[(i*cols+j)*step + first]
                        axs[i, j].set_title(subtitle, fontsize=14)
                    if labels:
                        axs[i, j].set_xlabel(labels[0], fontsize=12)
                        axs[i, j].set_ylabel(labels[1], fontsize=12)
                        
        if len(title) > 0:
            fig.suptitle(title, fontsize=16)
        # else:
        #     fig.suptitle(f'Entry Number: {(i*cols+j)*step + first}, First Entry: {first}', fontsize=16)
        fig.tight_layout()        
    

        # if len(blobs) > 0:
        #     for blob in blobs[i]:
        #         y, x, sigma = blob
        #         r = sigma * 2
        #         print(f'x = {x}, y = {y}, r = {r}')
        #         circle = plt.Circle((x, y), r, color='red', linewidth=2, fill=False)
        #         subplot.add_patch(circle)
 
        self.figs.append({"fig" : fig, "name" : title})
        # plt.show()
        return fig        

    def plot_cross_section(self, data, index, axis=0,title="Cross Section",labels=[],legend=[],clr='b',blobs=[]):
        fig = plt.figure(figsize = (5,4), dpi=100)
        subplot = fig.add_subplot(111)
        if type(data) == list or len(data.shape) > 2:
            colors = plt.cm.jet(np.linspace(0, 1, len(data)))  # Generate a range of colors
            for i, d in enumerate(data):
                if index < 0:
                    subplot.plot(np.sum(abs(d)**2, axis=axis), label=f"Sum (axis={axis})", color=colors[i])
                else:
                    if axis == 0:
                        subplot.plot(d[:, index], color=colors[i], label=f"Index {index} y axis")
                    else:
                        subplot.plot(d[index, :], color=colors[i], label=f"Index {index} x axis")
            subplot.legend(legend)  # Add a legend to distinguish the data
        else:
            if self.to_normalize:
                data = data / max(abs(data))
            if index < 0:
                subplot.plot(np.sum(abs(data)**2,axis=axis))
            else:
                if axis == 0:
                    subplot.plot(data[:,index],color=clr)
                else:
                    subplot.plot(data[index,:],color=clr)
        if len(blobs) > 0:
            if type(data) == list or len(data.shape) > 2:
                A = np.mean(data[0][blobs[0, 0].astype(int)-2:blobs[0, 0].astype(int)+2, blobs[0, 1].astype(int)-2:blobs[0, 1].astype(int)+2])
                if axis == 0:
                    g0 = gaussian_2d(index,np.linspace(0, data[0][:,index].shape[0], data[0][:,index].shape[0]), A, blobs[0, 1], blobs[0, 0], blobs[0, 2], 0)
                else:
                    g0 = gaussian_2d(np.linspace(0, data[0][:,index].shape[0], data[0][:,index].shape[0]), index, A, blobs[0, 1], blobs[0, 0], blobs[0, 2], 0)
            
            else:
                A = np.mean(data[blobs[0, 0].astype(int)-2:blobs[0, 0].astype(int)+2, blobs[0, 1].astype(int)-2:blobs[0, 1].astype(int)+2])
                if axis == 0:
                    g0 = gaussian_2d(index,np.linspace(0, data[:,index].shape[0], data[:,index].shape[0]), A, blobs[0, 1], blobs[0, 0], blobs[0, 2], 0)
                else:
                    g0 = gaussian_2d(np.linspace(0, data[:,index].shape[0], data[:,index].shape[0]), index, A, blobs[0, 1], blobs[0, 0], blobs[0, 2], 0)
                
            subplot.plot(g0, color='r')
            if len(legend) > 0:
                legend.append('Gaussian Fit')
            subplot.legend(legend)
        ax_names = ['y', 'x']
        title = title + f' on pix {index} ({ax_names[axis]} axis)'
        subplot.set_title(title)
        subplot.grid(True)
        if len(labels) == 2:
            subplot.set_xlabel(labels[0])
            subplot.set_ylabel(labels[1])
        self.figs.append({"fig" : fig, "name" : title})
        # plt.show()
        return fig
     
    def add_exp(self, exp_num):
        # check if the experiment number is already in the list
        if exp_num not in self.exp_nums:
            self.exp_nums.append(exp_num)

    def _position_figure_window(self, fig, x_pos, y_pos, width, height):
        """Position a figure window at the specified coordinates."""
        try:
            # Get the figure manager
            manager = fig.canvas.manager
            
            if hasattr(manager, 'window') and manager.window:
                # Try different methods based on the backend
                if hasattr(manager.window, 'wm_geometry'):
                    # For TkAgg backend
                    manager.window.wm_geometry(f"{width}x{height}+{x_pos}+{y_pos}")
                elif hasattr(manager.window, 'SetPosition'):
                    # For Qt backends
                    manager.window.SetPosition((x_pos, y_pos))
                elif hasattr(manager.window, 'move'):
                    # For other backends
                    manager.window.move(x_pos, y_pos)
                elif hasattr(manager.window, 'setGeometry'):
                    # For Qt backends (alternative)
                    manager.window.setGeometry(x_pos, y_pos, width, height)
        except Exception as e:
            # If positioning fails, just continue without positioning
            print(f"Warning: Could not position figure window: {e}")
            pass 
    def get_screen_dimensions(self):
        """Get the actual screen dimensions."""
        try:
            if tk is None:
                raise RuntimeError("tkinter is unavailable")
            # Try to get screen dimensions using tkinter
            root = tk.Tk()
            root.withdraw()  # Hide the window
            screen_width = root.winfo_screenwidth()
            screen_height = root.winfo_screenheight()
            root.destroy()
            return screen_width, screen_height
        except:
            # Fallback to default dimensions
            return 1920, 1080
                   
    def show(self, unite_plots=False, position_figures=True):            
        if unite_plots:
            # Create a new figure to combine all subplots
            w = len(self.figs)*5
            combined_fig, axes = plt.subplots(1, len(self.figs), figsize=(w, 5))
            # Iterate over the figures and their corresponding axes
            # Iterate over the figures and their corresponding subplot axes
            for ax, fig in zip(axes, self.figs):
                # Get the original axes from the figure
                original_ax = fig["fig"].gca()

                # Copy data (lines, plots) from the original axes to the new subplot
                for line in original_ax.get_lines():
                    ax.plot(line.get_xdata(), line.get_ydata(), label=line.get_label(), color=line.get_color())

                # Copy the title, labels, etc.
                ax.set_title(original_ax.get_title())
                ax.set_xlabel(original_ax.get_xlabel())
                ax.set_ylabel(original_ax.get_ylabel())
                # Copy the legend
                original_legend = original_ax.get_legend()
                if original_legend: #TODO: fix legend
                    handles, labels = original_ax.get_legend_handles_labels()
                    ax.legend(handles, labels)

            # Display the combined figure
            plt.tight_layout()
            plt.show()
        else:
            # Show individual figures at different screen positions
            if position_figures and len(self.figs) > 1:
                # Get actual screen dimensions
                screen_width, screen_height = self.get_screen_dimensions()
                
                # Calculate grid layout for positioning
                num_figs = len(self.figs)
                cols = int(np.ceil(np.sqrt(num_figs)))
                rows = int(np.ceil(num_figs / cols))
                
                # Calculate figure size and spacing with some padding
                padding = 50  # pixels
                offset = 40  # pixels
                available_width = screen_width - padding * 2
                available_height = screen_height - padding * 2
                
                fig_width = available_width // cols
                fig_height = available_height // rows
                
                for i, fig_info in enumerate(self.figs):
                    fig = fig_info["fig"]
                    
                    # Calculate position for this figure
                    row = i // cols
                    col = i % cols
                    
                    x_pos = padding + col * fig_width 
                    y_pos = padding + row * fig_height + row*offset
                    
                    # Set figure size (convert pixels to inches, assuming 100 DPI)
                    fig.set_size_inches(fig_width/100, fig_height/100)
                    
                    # Position the figure window
                    self._position_figure_window(fig, x_pos, y_pos, fig_width, fig_height)
            
            # Show all figures
            plt.show()
    
    def close(self):
        plt.close('all') 

    def save_plots(self, path,frmt="jpg"):

        
        for fig in self.figs:
            file_path = "{0}/{1}.{2}".format(self.save_path, path + fig["name"], frmt)
            os.makedirs(self.save_path + '/' + path, exist_ok=True)   
            print(f"Saving figure {fig['name']} to {self.save_path + '/' + path}") 
            if os.path.exists(file_path):
                os.remove(file_path)
               # 'G:/Shared drives/Elio/FDTD simulation/figures\CellsDesign\exp14922\Matlab\'
            fig["fig"].savefig(file_path, format=frmt)
    
    def get_figs(self):
        figs = []
        titles = []
        for fig in self.figs:
            figs.append(fig["fig"])
            titles.append(fig["name"])
        return figs, titles
