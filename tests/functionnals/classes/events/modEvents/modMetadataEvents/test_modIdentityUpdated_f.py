"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modMetadataEvents.modIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_modIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModIdentityUpdated
    target = ModTarget()
