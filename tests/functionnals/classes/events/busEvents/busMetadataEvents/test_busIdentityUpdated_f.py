"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busMetadataEvents.busIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_busIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusIdentityUpdated
    target = BusTarget()
