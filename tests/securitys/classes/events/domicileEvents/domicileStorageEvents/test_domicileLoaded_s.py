"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStorageEvents.domicileLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileLoaded
    target = DomicileTarget()