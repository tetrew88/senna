"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeMetadataEvents.childModeIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeIdentityUpdated
    target = ChildModeTarget()
