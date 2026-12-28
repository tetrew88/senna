"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modMetadataEvents.modExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_modExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModExtraDataUpdated
    target = ModTarget()
