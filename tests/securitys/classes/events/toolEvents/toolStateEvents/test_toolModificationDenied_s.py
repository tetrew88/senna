"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolModificationDenied
    target = ToolTarget()
