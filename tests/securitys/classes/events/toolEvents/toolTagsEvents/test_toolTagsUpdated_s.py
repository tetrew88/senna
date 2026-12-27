"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolTagsEvents.toolTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolTagsUpdated
    target = ToolTarget()
