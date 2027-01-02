"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeMetadataEvents.childModeIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeIdentityUpdated
    target = ChildModeTarget()
