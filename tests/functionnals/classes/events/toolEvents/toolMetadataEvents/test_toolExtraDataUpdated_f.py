"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolMetadataEvents.toolExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolExtraDataUpdated
    target = ToolTarget()
