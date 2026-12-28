"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modMetadataEvents.modDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_modDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModDescriptionUpdated
    target = ModTarget()
