"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeMetadataEvents.childModeExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeExtraDataUpdated
    target = ChildModeTarget()
