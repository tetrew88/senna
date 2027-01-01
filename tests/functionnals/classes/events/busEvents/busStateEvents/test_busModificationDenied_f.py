"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_busModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusModificationDenied
    target = BusTarget()
