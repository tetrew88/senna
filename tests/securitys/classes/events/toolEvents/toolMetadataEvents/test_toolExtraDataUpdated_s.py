"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolMetadataEvents.toolExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolExtraDataUpdated
    target = ToolTarget()
