"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStorageEvents.domicileSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileSaved
    target = DomicileTarget()