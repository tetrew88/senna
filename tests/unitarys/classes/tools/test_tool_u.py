"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.tools.tool import *

class Test_tool_u(unittest.TestCase):
    """
        testing class of the Tool

            attribute:
                tool: class to test

            test list:
                class conformity
                creation
                properties

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
                        merge_config
                    check methods:
                        check_toolId_conformity
                        check_toolType_conformity
                        check_toolName_conformity
                        check_toolVersion_conformity
                        check_toolConfig_conformity
                        check_attributes_conformity
                    config methods:
                        configure
                    update methods:
                        update
                    trans type methods:
                        to_dict
                        from_dict
                    base methods:
                        __str__
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.tool = Tool(
            id=1,
            toolId=10,
            toolType="fileTool",
            toolName="FilePathTool",
            toolVersion="1.0.0",
            toolConfig={"baseDir": "/tmp"},
            readOnly=False,
            classType="Tool",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="Tool",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.tool, Tool)
        assert isinstance(self.tool, MainClass)

        assert self.tool.toolId == 10
        assert self.tool.toolType == "fileTool"
        assert self.tool.toolName == "FilePathTool"
        assert self.tool.toolVersion == "1.0.0"
        assert self.tool.toolConfig == {"baseDir": "/tmp"}
        assert self.tool.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultTool = Tool(readOnly=False)
        assert defaultTool.toolId == 0
        assert defaultTool.toolType == "tool"
        assert defaultTool.toolName == "tool"
        assert defaultTool.toolVersion == "1.0.0"
        assert defaultTool.toolConfig == {}
        assert defaultTool.isConform == True

        with self.assertRaises(TypeError):
            Tool(toolId="bad_int")
        with self.assertRaises(TypeError):
            Tool(toolType=123)
        with self.assertRaises(TypeError):
            Tool(toolName=123)
        with self.assertRaises(TypeError):
            Tool(toolVersion=123)
        with self.assertRaises(TypeError):
            Tool(toolConfig={123: "bad_key"})

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.tool.toolId = 20
        assert self.tool.toolId == 20
        with self.assertRaises(TypeError):
            self.tool.toolId = "bad"

        self.tool.toolType = "processTool"
        assert self.tool.toolType == "processTool"
        with self.assertRaises(TypeError):
            self.tool.toolType = 123

        self.tool.toolName = "ProcessRunnerTool"
        assert self.tool.toolName == "ProcessRunnerTool"
        with self.assertRaises(TypeError):
            self.tool.toolName = 123

        self.tool.toolVersion = "2.1.0"
        assert self.tool.toolVersion == "2.1.0"
        with self.assertRaises(TypeError):
            self.tool.toolVersion = 123

        self.tool.toolConfig = {"timeout": 30}
        assert self.tool.toolConfig == {"timeout": 30}
        with self.assertRaises(TypeError):
            self.tool.toolConfig = {1: "invalid"}

        self.tool.lock()
        cfgCopy = self.tool.toolConfig
        cfgCopy["injected"] = True
        assert "injected" not in self.tool.toolConfig

        for attr, val in [("toolId", 1), ("toolType", "x"), ("toolName", "x"), ("toolVersion", "x"), ("toolConfig", {})]:
            with self.assertRaises(PermissionError):
                setattr(self.tool, attr, val)
                
    @freeze_time("0001-01-01 01:01:01")
    def test_toolConfig_is_copied(self):
        creationConfig = {"database": {"port": 1}}
        createdTool = Tool(toolConfig=creationConfig, readOnly=False)
        creationConfig["database"]["port"] = 99
        assert createdTool.toolConfig == {"database": {"port": 1}}

        setterConfig = {"timeout": 30, "database": {"port": 1}}
        self.tool.toolConfig = setterConfig
        setterConfig["timeout"] = 99
        setterConfig["database"]["port"] = 99
        assert self.tool.toolConfig == {"timeout": 30, "database": {"port": 1}}

        configureConfig = {"cache": {"size": 10}}
        assert self.tool.configure(configureConfig) == True
        configureConfig["cache"]["size"] = 99
        assert self.tool.toolConfig["cache"] == {"size": 10}

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.tool.to_dict()
        createdTool = Tool.__init_from_dict__(validDict)

        assert isinstance(createdTool, Tool)
        assert isinstance(createdTool, MainClass)
        assert createdTool.uuid == self.tool.uuid
        assert createdTool.toolId == 10
        assert createdTool.toolName == "FilePathTool"
        assert createdTool.isConform == True

        with self.assertRaises(TypeError):
            Tool.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            Tool.__init_from_dict__({"toolId": 10})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdTool = Tool.__init_from_json__(self.tool.to_json())
        assert isinstance(createdTool, Tool)
        assert createdTool.uuid == self.tool.uuid
        assert createdTool.toolName == "FilePathTool"
        with self.assertRaises(TypeError):
            Tool.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdTool = Tool.__init_from_bytes__(self.tool.to_bytes())
        assert isinstance(createdTool, Tool)
        assert createdTool.uuid == self.tool.uuid
        assert createdTool.toolName == "FilePathTool"
        with self.assertRaises(TypeError):
            Tool.__init_from_bytes__(False)

    def test_merge_config(self):
        currentConfig = {"db": {"host": "x", "port": 1}, "timeout": 30}
        assert Tool.merge_config(currentConfig, {"db": {"port": 2}, "debug": True}) == {"db": {"host": "x", "port": 2}, "timeout": 30, "debug": True}
        assert Tool.merge_config({"db": {"host": "x"}}, {"db": "sqlite"}) == {"db": "sqlite"}
        assert Tool.merge_config({"db": "sqlite"}, {"db": {"host": "x"}}) == {"db": {"host": "x"}}

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_configure_merges_nested_dict(self):
        self.tool.toolConfig = {"db": {"host": "x", "port": 1, "options": {"ssl": True, "retry": 1}}}
        newConfig = {"db": {"port": 2, "options": {"retry": 5}}}

        assert self.tool.configure(newConfig) == True
        assert self.tool.toolConfig == {"db": {"host": "x", "port": 2, "options": {"ssl": True, "retry": 5}}}
        assert newConfig == {"db": {"port": 2, "options": {"retry": 5}}}

    @freeze_time("0001-01-01 01:01:01")
    def test_methods_and_str(self):
        assert self.tool.check_toolId_conformity() == True
        assert self.tool.check_toolType_conformity() == True
        assert self.tool.check_toolName_conformity() == True
        assert self.tool.check_toolVersion_conformity() == True
        assert self.tool.check_toolConfig_conformity() == True
        assert self.tool.check_attributes_conformity() == True

        assert self.tool.configure({"encoding": "utf-8"}) == True
        assert self.tool.toolConfig["encoding"] == "utf-8"
        assert self.tool.configure({123: "bad"}) == False

        assert self.tool.update({"toolId": 99, "toolType": "systemTool", "toolName": "SystemTool", "toolVersion": "1.2.0", "toolConfig": {"shell": False}}) == True
        assert self.tool.toolName == "SystemTool"
        assert self.tool.update({"description": "parentUpdated"}) == True
        assert self.tool.description == "parentUpdated"

        exported = self.tool.to_dict()
        rebuilt = Tool(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.tool
        assert rebuilt.from_dict({"toolId": 1, "toolType": "t", "toolName": "n", "toolVersion": "1.0", "toolConfig": {}}) == False
        assert rebuilt.from_dict({}) == False

        assert "toolName: SystemTool" in str(self.tool)
        assert "toolConfig" not in str(self.tool)
        self.tool._toolName = 123
        assert self.tool.check_toolName_conformity() == False
        assert self.tool.check_attributes_conformity() == False
        assert str(self.tool) == "class not conform"