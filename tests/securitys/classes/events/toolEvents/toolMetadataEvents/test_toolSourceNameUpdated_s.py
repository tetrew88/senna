"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolMetadataEvents.toolSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolSourceNameUpdated
    target = ToolTarget()
