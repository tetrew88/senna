"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modMetadataEvents.modDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_modDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModDescriptionUpdated
    target = ModTarget()
