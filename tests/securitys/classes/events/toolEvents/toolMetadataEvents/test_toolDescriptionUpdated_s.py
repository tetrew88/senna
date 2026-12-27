"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolMetadataEvents.toolDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolDescriptionUpdated
    target = ToolTarget()
