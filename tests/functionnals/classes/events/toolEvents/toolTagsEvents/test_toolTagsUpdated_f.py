"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolTagsEvents.toolTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolTagsUpdated
    target = ToolTarget()
