import copy
import opsc
import oobb
import oobb_base
import yaml
import os
import scad_help

def main(**kwargs):
    make_scad(**kwargs)

def make_scad(**kwargs):
    parts = []

    typ = kwargs.get("typ", "")

    if typ == "":
        #setup    
        #typ = "all"
        typ = "fast"
        #typ = "manual"

    oomp_mode = "project"
    #oomp_mode = "oobb"

    test = False
    #test = True

    if typ == "all":
        filter = ""; save_type = "all"; navigation = True; overwrite = True; modes = ["3dpr"]; oomp_run = True; test = False
        #default
        #filter = ""; save_type = "all"; navigation = True; overwrite = True; modes = ["3dpr"]; oomp_run = True; test = False
    elif typ == "fast":
        filter = ""; save_type = "none"; navigation = False; overwrite = True; modes = ["3dpr"]; oomp_run = False
        #default
        #filter = ""; save_type = "none"; navigation = False; overwrite = True; modes = ["3dpr"]; oomp_run = False
    elif typ == "manual":
    #filter
        filter = ""
        #filter = "test"

    #save_type
        save_type = "none"
        #save_type = "all"
        
    #navigation        
        #navigation = False
        navigation = True    

    #overwrite
        overwrite = True
                
    #modes
        #modes = ["3dpr", "laser", "true"]
        modes = ["3dpr"]
        #modes = ["laser"]    

    #oomp_run
        oomp_run = True
        #oomp_run = False    

    #adding to kwargs
    kwargs["filter"] = filter
    kwargs["save_type"] = save_type
    kwargs["navigation"] = navigation
    kwargs["overwrite"] = overwrite
    kwargs["modes"] = modes
    kwargs["oomp_mode"] = oomp_mode
    kwargs["oomp_run"] = oomp_run
    
       
    # project_variables
    if True:
        pass
    
    # declare parts
    if True:

        directory_name = os.path.dirname(__file__) 
        directory_name = directory_name.replace("/", "\\")
        project_name = directory_name.split("\\")[-1]
        #max 60 characters
        length_max = 40
        if len(project_name) > length_max:
            project_name = project_name[:length_max]
            #if ends with a _ remove it 
            if project_name[-1] == "_":
                project_name = project_name[:-1]
                
        #defaults
        kwargs["size"] = "oobb"
        kwargs["width"] = 1
        kwargs["height"] = 1
        kwargs["thickness"] = 3
        #oomp_bits
        if oomp_mode == "project":
            kwargs["oomp_classification"] = "project"
            kwargs["oomp_type"] = "github"
            kwargs["oomp_size"] = "oomlout"
            kwargs["oomp_color"] = project_name
            kwargs["oomp_description_main"] = ""
            kwargs["oomp_description_extra"] = ""
            kwargs["oomp_manufacturer"] = ""
            kwargs["oomp_part_number"] = ""
        elif oomp_mode == "oobb":
            kwargs["oomp_classification"] = "oobb"
            kwargs["oomp_type"] = "part"
            kwargs["oomp_size"] = ""
            kwargs["oomp_color"] = ""
            kwargs["oomp_description_main"] = ""
            kwargs["oomp_description_extra"] = ""
            kwargs["oomp_manufacturer"] = ""
            kwargs["oomp_part_number"] = ""

        part_default = {} 
       
        part_default["project_name"] = project_name
        part_default["full_shift"] = [0, 0, 0]
        part_default["full_rotations"] = [0, 0, 0]
        

        things = []
        thing = {}
        #width 7 height 1 magnet hardware_magnet_cylinder_10_mm_diameter_2_mm_depth spacing = 15 number of magnets = 5
        thing["width"] = 7
        thing["height"] = 1
        thing["thickness"] = 3
        thing["magnet_type"] = "hardware_magnet_cylinder_10_mm_diameter_2_mm_depth"
        thing["magnet_spacing"] = 15
        thing["number_of_magnets"] = 5
        things.append(copy.deepcopy(thing))

        
        thing = {}
        thing["width"] = 7
        thing["height"] = 1.5
        thing["thickness"] = 4
        thing["magnet_type"] = "hardware_magnet_cylinder_15_mm_diameter_2_75_mm_depth"
        thing["magnet_spacing"] = 22.5
        thing["number_of_magnets"] = 4
        things.append(copy.deepcopy(thing))

        styles = ["","countersunk", "nut"]

        for thing in things:
            for style in styles:
                if style != "nut" or style == "nut" and thing["thickness"] >= 4: 
                    part = copy.deepcopy(part_default)
                    
                    p3 = copy.deepcopy(kwargs)
                    p3["style"] = style.strip()
                    p3.update(thing)
                    #p3["thickness"] = 6
                    p3["extra"] = ""
                    magnet_type = thing.get("magnet_type", "")
                    p3["extra"] += f"magnet_{magnet_type}"
                    style = style.strip()
                    if style != "":
                        p3["extra"] += f"_{style}_style"
                    part["kwargs"] = p3
                    nam = "base"
                    part["name"] = nam
                    if oomp_mode == "oobb":
                        p3["oomp_size"] = nam
                    if not test:
                        pass
                        parts.append(part)


    kwargs["parts"] = parts

    scad_help.make_parts(**kwargs)

    #generate navigation
    if navigation:
        sort = []
        #sort.append("extra")
        sort.append("name")
        sort.append("width")
        sort.append("height")
        sort.append("thickness")
        
        scad_help.generate_navigation(sort = sort)


def get_base(thing, **kwargs):

    prepare_print = kwargs.get("prepare_print", False)
    width = kwargs.get("width", 1)
    height = kwargs.get("height", 1)
    depth = kwargs.get("thickness", 3)                    
    rot = kwargs.get("rot", [0, 0, 0])
    pos = kwargs.get("pos", [0, 0, 0])
    extra = kwargs.get("extra", "")
    
    style = kwargs.get("style", "")
    magnet_type = kwargs.get("magnet_type", "")
    number_of_magnets = kwargs.get("number_of_magnets", 0)
    magnet_spacing = kwargs.get("magnet_spacing", 15)

    #add plate
    if True:
        p3 = copy.deepcopy(kwargs)
        p3["type"] = "positive"
        p3["shape"] = f"oobb_plate"    
        p3["depth"] = depth
        #p3["holes"] = True         uncomment to include default holes
        #p3["m"] = "#"
        pos1 = copy.deepcopy(pos)         
        p3["pos"] = pos1
        oobb_base.append_full(thing,**p3)
        
    #add holes seperate
    if True:
        if style == "":
            p3 = copy.deepcopy(kwargs)
            p3["type"] = "p"
            p3["shape"] = f"oobb_holes"
            p3["both_holes"] = True  
            p3["depth"] = depth
            p3["holes"] = ["top","bottom"]
            #p3["m"] = "#"
            pos1 = copy.deepcopy(pos)         
            p3["pos"] = pos1
            oobb_base.append_full(thing,**p3)
        if style == "countersunk":
            p3 = copy.deepcopy(kwargs)
            p3["type"] = "n"
            p3["shape"] = f"oobb_screw_countersunk"
            p3["radius_name"] = "m3"
            p3["depth"] = depth
            #p3["m"] = "#"
            poss = []
            if True:
                pos1 = copy.deepcopy(pos)
                pos1[2] += depth
                
                shift_x = (width-1)/2 * 15
                pos11 = copy.deepcopy(pos1)
                pos11[0] += shift_x
                poss.append(pos11)
                pos12 = copy.deepcopy(pos1)
                pos12[0] += -shift_x
                poss.append(pos12)
            p3["pos"] = poss
            p3["m"] = "#"
            oobb_base.append_full(thing,**p3)
        if style == "nut":
            p3 = copy.deepcopy(kwargs)
            p3["type"] = "n"
            p3["shape"] = f"oobb_nut"
            p3["overhang"] = True
            p3["radius_name"] = "m3"
            p3["hole"] = True
            
            p3["zz"] = "top"
            p3["m"] = "#"
            poss = []
            if True:
                pos1 = copy.deepcopy(pos)
                pos1[2] += depth
                
                shift_x = (width-1)/2 * 15
                pos11 = copy.deepcopy(pos1)
                pos11[0] += shift_x
                poss.append(pos11)
                pos12 = copy.deepcopy(pos1)
                pos12[0] += -shift_x
                poss.append(pos12)
            p3["pos"] = poss
            p3["m"] = "#"
            oobb_base.append_full(thing,**p3)



    #add magnets
    if True:
        diameter = 20
        depth_magnet = 5
        if magnet_type == "hardware_magnet_cylinder_10_mm_diameter_2_mm_depth":
            diameter = 10
            depth_magnet = 2
        elif magnet_type == "hardware_magnet_cylinder_15_mm_diameter_2_75_mm_depth":
            diameter = 15
            depth_magnet = 2.75
        p3 = copy.deepcopy(kwargs)
        p3["type"] = "n"
        p3["shape"] = f"oobb_cylinder"
        p3["radius"] = diameter/2
        p3["depth"] = depth_magnet
        pos1 = copy.deepcopy(pos)
        pos1[2] += depth_magnet/2
        poss = []
        start_position = -((number_of_magnets -1) * magnet_spacing)/2
        for i in range(number_of_magnets):
            pos11 = copy.deepcopy(pos1)
            pos11[0] += start_position + i * magnet_spacing
            poss.append(pos11)
        p3["pos"] = poss
        p3["m"] = "#"
        oobb_base.append_full(thing,**p3)

    if prepare_print:
        #put into a rotation object
        components_second = copy.deepcopy(thing["components"])
        return_value_2 = {}
        return_value_2["type"]  = "rotation"
        return_value_2["typetype"]  = "p"
        pos1 = copy.deepcopy(pos)
        pos1[0] += 50
        return_value_2["pos"] = pos1
        return_value_2["rot"] = [180,0,0]
        return_value_2["objects"] = components_second
        
        thing["components"].append(return_value_2)

    
        #add slice # top
        p3 = copy.deepcopy(kwargs)
        p3["type"] = "n"
        p3["shape"] = f"oobb_slice"
        pos1 = copy.deepcopy(pos)
        pos1[0] += -500/2
        pos1[1] += 0
        pos1[2] += -500/2        
        p3["pos"] = pos1
        #p3["m"] = "#"
        oobb_base.append_full(thing,**p3)
    
if __name__ == '__main__':
    kwargs = {}
    main(**kwargs)