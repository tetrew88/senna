"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolMetadataEvents.toolIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolIdentityUpdated
    target = ToolTarget()
