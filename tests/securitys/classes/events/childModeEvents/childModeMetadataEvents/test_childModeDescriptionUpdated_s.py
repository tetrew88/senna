"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeMetadataEvents.childModeDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeDescriptionUpdated
    target = ChildModeTarget()
