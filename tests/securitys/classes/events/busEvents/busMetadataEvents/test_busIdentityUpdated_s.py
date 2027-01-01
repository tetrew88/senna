"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busMetadataEvents.busIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_busIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusIdentityUpdated
    target = BusTarget()
