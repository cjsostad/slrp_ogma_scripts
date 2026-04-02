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
        prefix_param = parameters[4]
        if prefix_param.valueAsText:
            val = prefix_param.valueAsText
            if not val.endswith("_"):
                prefix_param.setWarningMessage(
                    "Prefix should end with an underscore (e.g. CAR_RCA_)."
                )
            elif "'" in val:
                prefix_param.setErrorMessage(
                    "Prefix must not contain single-quote characters."
                )
            else:
                prefix_param.clearMessage()
        return

    def execute(self, parameters, messages):
        import uuid

        arcpy.env.overwriteOutput = True

        fc_1 = parameters[0].valueAsText
        field_1 = parameters[1].valueAsText
        fc_2 = parameters[2].valueAsText
        field_2 = parameters[3].valueAsText
        prefix = parameters[4].valueAsText
        is_new_prefix = parameters[5].value  # bool
        just_display = parameters[6].value   # bool

        # Sanitize prefix for safe SQL interpolation
        safe_prefix = prefix.replace("'", "''")

        # Unique layer names to avoid collisions across runs
        uid = uuid.uuid4().hex[:8]
        lyr_1 = f"fc1_prefix_{uid}"
        lyr_2 = f"fc2_prefix_{uid}"
        lyr_null = f"fc1_null_{uid}"
        temp_layers = []

        try:
            arcpy.AddMessage(f"Non-Legal FC: {fc_1}")
            arcpy.AddMessage(f"Non-Legal Field: {field_1}")
            arcpy.AddMessage(f"Legal FC: {fc_2}")
            arcpy.AddMessage(f"Legal Field: {field_2}")
            arcpy.AddMessage(f"Prefix: {prefix}")
            arcpy.AddMessage(f"Is a new prefix? {is_new_prefix}")
            arcpy.AddMessage(f"Just display value, don't update? {just_display}\n")

            # Check if prefix already exists in either FC
            where_1 = f"{arcpy.AddFieldDelimiters(fc_1, field_1)} LIKE '{safe_prefix}%'"
            arcpy.management.MakeFeatureLayer(fc_1, lyr_1, where_1)
            temp_layers.append(lyr_1)
            count_1 = int(arcpy.management.GetCount(lyr_1)[0])

            where_2 = f"{arcpy.AddFieldDelimiters(fc_2, field_2)} LIKE '{safe_prefix}%'"
            arcpy.management.MakeFeatureLayer(fc_2, lyr_2, where_2)
            temp_layers.append(lyr_2)
            count_2 = int(arcpy.management.GetCount(lyr_2)[0])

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

                suffix_values = []

                # Scan non-legal FC  - strip the known prefix to get the numeric suffix
                with arcpy.da.SearchCursor(lyr_1, [field_1]) as cursor:
                    for (val,) in cursor:
                        if val and val.startswith(prefix):
                            suffix_str = val[len(prefix):]
                            try:
                                suffix_values.append(int(suffix_str))
                            except ValueError:
                                arcpy.AddWarning(
                                    f"            {val} does not have an integer suffix...skipping."
                                )

                # Scan legal FC
                with arcpy.da.SearchCursor(lyr_2, [field_2]) as cursor:
                    for (val,) in cursor:
                        if val and val.startswith(prefix):
                            suffix_str = val[len(prefix):]
                            try:
                                suffix_values.append(int(suffix_str))
                            except ValueError:
                                arcpy.AddWarning(
                                    f"            {val} does not have an integer suffix...skipping."
                                )

                if not suffix_values:
                    arcpy.AddError("No valid numbered suffixes found in either feature class.")
                    return

                highest_suffix = max(suffix_values)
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

                # Determine the workspace for the Editor
                desc = arcpy.Describe(fc_1)
                container = desc.path
                container_desc = arcpy.Describe(container)
                if container_desc.dataType == "FeatureDataset":
                    workspace = container_desc.path
                else:
                    workspace = container
                arcpy.AddMessage(f"Workspace: {workspace}")

                where_null = (
                    f"{arcpy.AddFieldDelimiters(fc_1, field_1)} = '' OR "
                    f"{arcpy.AddFieldDelimiters(fc_1, field_1)} IS NULL"
                )
                arcpy.management.MakeFeatureLayer(fc_1, lyr_null, where_null)
                temp_layers.append(lyr_null)

                update_count = 0
                edit = arcpy.da.Editor(workspace)
                edit.startEditing(True, True)
                try:
                    edit.startOperation()

                    with arcpy.da.UpdateCursor(lyr_null, [field_1]) as cursor:
                        for row in cursor:
                            arcpy.AddMessage(f"    {prefix}{next_value}")
                            row[0] = f"{prefix}{next_value}"
                            cursor.updateRow(row)
                            next_value += 1
                            update_count += 1

                    edit.stopOperation()
                    edit.stopEditing(True)
                except Exception:
                    edit.stopEditing(False)
                    raise

                arcpy.AddMessage(f"\nDone. Updated {update_count} feature(s).")
            else:
                arcpy.AddWarning("Display only box checked - data was not updated.")

        finally:
            # Clean up temporary feature layers
            for lyr in temp_layers:
                try:
                    arcpy.management.Delete(lyr)
                except Exception:
                    pass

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

