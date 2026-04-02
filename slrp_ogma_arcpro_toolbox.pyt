# ArcGIS Pro 3 Toolbox Template

#===========================================================================
# Script name: Arcgis Pro 3 Toolbox Template
# Author: https://pro.arcgis.com/en/pro-app/latest/arcpy/geoprocessing_and_python/a-template-for-python-toolboxes.htm

# Created on: 03_18_26
# 
#

# 
#
# 
#============================================================================

import arcpy
import os


class Toolbox:
    def __init__(self):
        """Define the toolbox (the name of the toolbox is the name of the
        .pyt file)."""
        self.label = "Descriptive Name of your Toolbox"
        self.alias = "toolbox"

        # List of tool classes associated with this toolbox
        self.tools = [FindDuplicates, UpdateSeqNumbers, UpdateSeqNumOgmaLegalandNon, CheckGeom, AttributeQa, CompareNumRecords]  
       
        # Insert the name of each tool in your toolbox if you have more than one. 
        # i.e. self.tools = [FullSiteOverviewMaps, ExportSiteAndImageryLayout, Amendment]


class FindDuplicates(object):
    def __init__(self):
        """Define the tool (tool name is the name of the class)."""
        self.label = "Find Duplicates"
        self.description = ""

    def getParameterInfo(self):

        #This parameter is your first parameter, you can change the name, display name, and data type as needed. 
        #You can also add more parameters by copying and pasting this code and changing the parameter name, display name, and data type as needed.
        param_1 = arcpy.Parameter(
            displayName = "Parameter 1",
            name="param_1",
            datatype="String",
            parameterType="Required",
            direction="Input")
        
        
        # Second parameter - optional string input
        param_2 = arcpy.Parameter(
            displayName="Parameter 2",
            name="param_2",
            datatype="String",
            parameterType="Optional",
            direction="Input"
            )

        # Third parameter - example of a feature class input with a filter
        param_3 = arcpy.Parameter(
            displayName="Parameter 3",
            name="param_3",
            datatype="DEFeatureClass",
            parameterType="Optional",
            direction="Input"
            )
        param_3.filter.list = ["Polygon"]  # Example filter: only allow polygon feature classes 

        parameters = [param_1, param_2, param_3]  # Each parameter name needs to be in here, separated by a comma

        return parameters

    def isLicensed(self):
        return True

    def updateParameters(self, parameters):
        return

    def updateMessages(self, parameters):
        return

    def execute(self, parameters, messages):
        return

    def postExecute(self, parameters):
        return


class UpdateSeqNumbers(object):
    def __init__(self):
        """Define the tool (tool name is the name of the class)."""
        self.label = "Update Sequential Numbers"
        self.description = ""

    def getParameterInfo(self):

    #This parameter is your first parameter, you can change the name, display name, and data type as needed. 
    #You can also add more parameters by copying and pasting this code and changing the parameter name, display name, and data type as needed.
        param_1 = arcpy.Parameter(
            displayName = "Parameter 1",
            name="param_1",
            datatype="String",
            parameterType="Required",
            direction="Input")
        
        
        # Second parameter - optional string input
        param_2 = arcpy.Parameter(
            displayName="Parameter 2",
            name="param_2",
            datatype="String",
            parameterType="Optional",
            direction="Input"
            )

        # Third parameter - example of a feature class input with a filter
        param_3 = arcpy.Parameter(
            displayName="Parameter 3",
            name="param_3",
            datatype="DEFeatureClass",
            parameterType="Optional",
            direction="Input"
            )
        param_3.filter.list = ["Polygon"]  # Example filter: only allow polygon feature classes 

        parameters = [param_1, param_2, param_3]  # Each parameter name needs to be in here, separated by a comma

        return parameters

    def isLicensed(self):
        return True

    def updateParameters(self, parameters):
        return

    def updateMessages(self, parameters):
        return

    def execute(self, parameters, messages):
        return

    def postExecute(self, parameters):
        return


class UpdateSeqNumOgmaLegalandNon(object):
    def __init__(self):
        """Define the tool (tool name is the name of the class)."""
        self.label = "Update Sequential Number OGMA Legal and Non-Legal"
        self.description = (
            "Finds the highest sequential number across both the legal and "
            "non-legal OGMA feature classes for a given prefix, then updates "
            "empty/null records in the non-legal feature class with the next "
            "sequential values."
        )

    def getParameterInfo(self):

        fc_1 = arcpy.Parameter(
            displayName="Non-Legal Feature Class",
            name="fc_1",
            datatype="DEFeatureClass",
            parameterType="Required",
            direction="Input")

        field_1 = arcpy.Parameter(
            displayName="Non-Legal PROVID Field",
            name="field_1",
            datatype="Field",
            parameterType="Required",
            direction="Input")
        field_1.parameterDependencies = [fc_1.name]

        fc_2 = arcpy.Parameter(
            displayName="Legal Feature Class",
            name="fc_2",
            datatype="DEFeatureClass",
            parameterType="Required",
            direction="Input")

        field_2 = arcpy.Parameter(
            displayName="Legal PROVID Field",
            name="field_2",
            datatype="Field",
            parameterType="Required",
            direction="Input")
        field_2.parameterDependencies = [fc_2.name]

        prefix = arcpy.Parameter(
            displayName="Prefix (e.g. CAR_RCA_)",
            name="prefix",
            datatype="GPString",
            parameterType="Required",
            direction="Input")

        is_new_prefix = arcpy.Parameter(
            displayName="This will be a new prefix",
            name="is_new_prefix",
            datatype="GPBoolean",
            parameterType="Optional",
            direction="Input")
        is_new_prefix.value = False

        just_display = arcpy.Parameter(
            displayName="Just display next value - do not update",
            name="just_display",
            datatype="GPBoolean",
            parameterType="Optional",
            direction="Input")
        just_display.value = False

        return [fc_1, field_1, fc_2, field_2, prefix, is_new_prefix, just_display]

    def isLicensed(self):
        return True

    def updateParameters(self, parameters):
        return

    def updateMessages(self, parameters):
        return

    def execute(self, parameters, messages):
        arcpy.env.overwriteOutput = True

        fc_1 = parameters[0].valueAsText
        field_1 = parameters[1].valueAsText
        fc_2 = parameters[2].valueAsText
        field_2 = parameters[3].valueAsText
        prefix = parameters[4].valueAsText
        is_new_prefix = parameters[5].value  # bool
        just_display = parameters[6].value   # bool

        arcpy.AddMessage(f"Non-Legal FC: {fc_1}")
        arcpy.AddMessage(f"Non-Legal Field: {field_1}")
        arcpy.AddMessage(f"Legal FC: {fc_2}")
        arcpy.AddMessage(f"Legal Field: {field_2}")
        arcpy.AddMessage(f"Prefix: {prefix}")
        arcpy.AddMessage(f"Is a new prefix? {is_new_prefix}")
        arcpy.AddMessage(f"Just display value, don't update? {just_display}\n")

        # Check if prefix already exists in either FC
        where_1 = f"{arcpy.AddFieldDelimiters(fc_1, field_1)} LIKE '{prefix}%'"
        arcpy.management.MakeFeatureLayer(fc_1, "fc_1_lyr", where_1)
        count_1 = int(arcpy.management.GetCount("fc_1_lyr")[0])

        where_2 = f"{arcpy.AddFieldDelimiters(fc_2, field_2)} LIKE '{prefix}%'"
        arcpy.management.MakeFeatureLayer(fc_2, "fc_2_lyr", where_2)
        count_2 = int(arcpy.management.GetCount("fc_2_lyr")[0])

        total_prefix_count = count_1 + count_2

        if total_prefix_count == 0:
            arcpy.AddWarning(f"{prefix} is a new prefix.")
            if not is_new_prefix:
                arcpy.AddError(
                    'Please rerun the tool with the "This will be a new prefix" box checked.'
                )
                return
        else:
            arcpy.AddWarning(f"{prefix} already exists in one of the feature classes.\n")
            if is_new_prefix:
                arcpy.AddError(
                    "If you are sure you want to proceed using this prefix, "
                    'rerun the tool with the "This will be a new prefix" box unchecked.'
                )
                return

        # Determine the next sequential value
        if is_new_prefix:
            arcpy.AddWarning(
                f"{prefix} is a new prefix. Numbering will start at {prefix}1."
            )
            next_value = 1
        else:
            arcpy.AddWarning(
                f"Searching through {count_1} features with prefix {prefix} "
                f"in {os.path.basename(fc_1)}"
            )
            arcpy.AddWarning(
                f"Searching through {count_2} features with prefix {prefix} "
                f"in {os.path.basename(fc_2)}\n"
            )

            the_list = []

            # Scan non-legal FC
            with arcpy.da.SearchCursor("fc_1_lyr", [field_1]) as cursor:
                for (val,) in cursor:
                    split_list = val.split("_")
                    if len(split_list) == 3:
                        number_suffix = split_list[2]
                    elif len(split_list) == 4:
                        number_suffix = split_list[3]
                    else:
                        continue
                    try:
                        the_list.append(int(number_suffix))
                    except ValueError:
                        arcpy.AddWarning(
                            f"            {val} does not have an integer as a suffix...skipping."
                        )

            # Scan legal FC
            with arcpy.da.SearchCursor("fc_2_lyr", [field_2]) as cursor:
                for (val,) in cursor:
                    split_list = val.split("_")
                    if len(split_list) == 3:
                        number_suffix = split_list[2]
                    elif len(split_list) == 4:
                        number_suffix = split_list[3]
                    else:
                        continue
                    try:
                        the_list.append(int(number_suffix))
                    except ValueError:
                        arcpy.AddWarning(
                            f"            {val} does not have an integer as a suffix...skipping."
                        )

            if not the_list:
                arcpy.AddError("No valid numbered suffixes found in either feature class.")
                return

            highest_suffix = max(the_list)
            next_value = highest_suffix + 1

            arcpy.AddWarning(
                f"The highest value in either dataset is {prefix}{highest_suffix}. "
                f"Numbering for new features will start at {prefix}{next_value}."
            )

        # Update null/empty records in the non-legal FC
        if not just_display:
            arcpy.AddMessage(
                f"Updating {field_1}, starting with {prefix}{next_value}:"
            )

            fds = os.path.dirname(fc_1)
            workspace = os.path.dirname(fds) if fds else fc_1
            arcpy.AddMessage(f"workspace: {fds}")

            where_null = (
                f"{arcpy.AddFieldDelimiters(fc_1, field_1)} = '' OR "
                f"{arcpy.AddFieldDelimiters(fc_1, field_1)} IS NULL"
            )
            arcpy.management.MakeFeatureLayer(fc_1, "fc_1_null_lyr", where_null)

            edit = arcpy.da.Editor(workspace)
            edit.startEditing(True, True)
            edit.startOperation()

            with arcpy.da.UpdateCursor("fc_1_null_lyr", [field_1]) as cursor:
                for row in cursor:
                    arcpy.AddMessage(f"    {prefix}{next_value}")
                    row[0] = f"{prefix}{next_value}"
                    cursor.updateRow(row)
                    next_value += 1

            edit.stopOperation()
            edit.stopEditing(True)
        else:
            arcpy.AddWarning("Display only box checked - data was not updated.")

    def postExecute(self, parameters):
        return


class CheckGeom(object):
    def __init__(self):
        """Define the tool (tool name is the name of the class)."""
        self.label = "Check Geometry"
        self.description = ""

    def getParameterInfo(self):

        #This parameter is your first parameter, you can change the name, display name, and data type as needed. 
        #You can also add more parameters by copying and pasting this code and changing the parameter name, display name, and data type as needed.
        param_1 = arcpy.Parameter(
            displayName = "Parameter 1",
            name="param_1",
            datatype="String",
            parameterType="Required",
            direction="Input")
        
        
        # Second parameter - optional string input
        param_2 = arcpy.Parameter(
            displayName="Parameter 2",
            name="param_2",
            datatype="String",
            parameterType="Optional",
            direction="Input"
            )

        # Third parameter - example of a feature class input with a filter
        param_3 = arcpy.Parameter(
            displayName="Parameter 3",
            name="param_3",
            datatype="DEFeatureClass",
            parameterType="Optional",
            direction="Input"
            )
        param_3.filter.list = ["Polygon"]  # Example filter: only allow polygon feature classes 

        parameters = [param_1, param_2, param_3]  # Each parameter name needs to be in here, separated by a comma

        return parameters

    def isLicensed(self):
        return True

    def updateParameters(self, parameters):
        return

    def updateMessages(self, parameters):
        return

    def execute(self, parameters, messages):
        return

    def postExecute(self, parameters):
        return


class AttributeQa(object):
    def __init__(self):
        """Define the tool (tool name is the name of the class)."""
        self.label = "Attribute QA"
        self.description = ""

    def getParameterInfo(self):

        #This parameter is your first parameter, you can change the name, display name, and data type as needed. 
        #You can also add more parameters by copying and pasting this code and changing the parameter name, display name, and data type as needed.
        param_1 = arcpy.Parameter(
            displayName = "Parameter 1",
            name="param_1",
            datatype="String",
            parameterType="Required",
            direction="Input")
        
        
        # Second parameter - optional string input
        param_2 = arcpy.Parameter(
            displayName="Parameter 2",
            name="param_2",
            datatype="String",
            parameterType="Optional",
            direction="Input"
            )

        # Third parameter - example of a feature class input with a filter
        param_3 = arcpy.Parameter(
            displayName="Parameter 3",
            name="param_3",
            datatype="DEFeatureClass",
            parameterType="Optional",
            direction="Input"
            )
        param_3.filter.list = ["Polygon"]  # Example filter: only allow polygon feature classes 

        parameters = [param_1, param_2, param_3]  # Each parameter name needs to be in here, separated by a comma

        return parameters
    def isLicensed(self):
        return True

    def updateParameters(self, parameters):
        return

    def updateMessages(self, parameters):
        return

    def execute(self, parameters, messages):
        return

    def postExecute(self, parameters):
        return


class CompareNumRecords(object):
    def __init__(self):
        """Define the tool (tool name is the name of the class)."""
        self.label = "Compare Number of Records"
        self.description = ""

    def getParameterInfo(self):

        #This parameter is your first parameter, you can change the name, display name, and data type as needed. 
        #You can also add more parameters by copying and pasting this code and changing the parameter name, display name, and data type as needed.
        param_1 = arcpy.Parameter(
            displayName = "Parameter 1",
            name="param_1",
            datatype="String",
            parameterType="Required",
            direction="Input")
        
        
        # Second parameter - optional string input
        param_2 = arcpy.Parameter(
            displayName="Parameter 2",
            name="param_2",
            datatype="String",
            parameterType="Optional",
            direction="Input"
            )

        # Third parameter - example of a feature class input with a filter
        param_3 = arcpy.Parameter(
            displayName="Parameter 3",
            name="param_3",
            datatype="DEFeatureClass",
            parameterType="Optional",
            direction="Input"
            )
        param_3.filter.list = ["Polygon"]  # Example filter: only allow polygon feature classes 

        parameters = [param_1, param_2, param_3]  # Each parameter name needs to be in here, separated by a comma

        return parameters
    def isLicensed(self):
        return True

    def updateParameters(self, parameters):
        return

    def updateMessages(self, parameters):
        return

    def execute(self, parameters, messages):
        return

    def postExecute(self, parameters):
        return

