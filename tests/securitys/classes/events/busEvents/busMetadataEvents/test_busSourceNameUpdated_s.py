"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busMetadataEvents.busSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_busSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusSourceNameUpdated
    target = BusTarget()
