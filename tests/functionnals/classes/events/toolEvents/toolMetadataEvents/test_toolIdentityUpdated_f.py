"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolMetadataEvents.toolIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolIdentityUpdated
    target = ToolTarget()
