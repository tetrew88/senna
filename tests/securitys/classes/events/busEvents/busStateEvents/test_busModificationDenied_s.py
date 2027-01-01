"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_busModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusModificationDenied
    target = BusTarget()
