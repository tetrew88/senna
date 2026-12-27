"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolMetadataEvents.toolDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolDescriptionUpdated
    target = ToolTarget()
