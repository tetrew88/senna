"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modMetadataEvents.modIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_modIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModIdentityUpdated
    target = ModTarget()
