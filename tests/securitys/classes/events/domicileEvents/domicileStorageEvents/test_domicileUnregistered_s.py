"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStorageEvents.domicileUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileUnregistered
    target = DomicileTarget()