"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolMetadataEvents.toolConfigUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolConfigUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolConfigUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolConfigUpdated
    target = ToolTarget()
