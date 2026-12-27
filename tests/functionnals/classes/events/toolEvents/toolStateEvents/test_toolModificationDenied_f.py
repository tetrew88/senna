"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolModificationDenied
    target = ToolTarget()
