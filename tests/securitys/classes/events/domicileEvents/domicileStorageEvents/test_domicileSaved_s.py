"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStorageEvents.domicileSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileSaved
    target = DomicileTarget()