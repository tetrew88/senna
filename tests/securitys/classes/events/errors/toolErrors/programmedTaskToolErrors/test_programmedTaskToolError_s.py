"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.programmedTaskToolErrors.programmedTaskToolError import *
from classes.tools.programmedTaskTools.programmedTaskTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskToolError
    target = ToolTarget(ProgrammedTaskTool)
