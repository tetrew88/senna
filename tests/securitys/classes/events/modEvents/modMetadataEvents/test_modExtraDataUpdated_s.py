"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modMetadataEvents.modExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_modExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModExtraDataUpdated
    target = ModTarget()
