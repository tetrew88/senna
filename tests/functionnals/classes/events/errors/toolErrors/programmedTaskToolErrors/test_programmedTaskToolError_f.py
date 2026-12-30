"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.programmedTaskToolErrors.programmedTaskToolError import *
from classes.tools.programmedTaskTools.programmedTaskTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskToolError
    target = ToolTarget(ProgrammedTaskTool)
