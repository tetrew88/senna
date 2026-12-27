"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolMetadataEvents.toolConfigUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolConfigUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolConfigUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolConfigUpdated
    target = ToolTarget()
