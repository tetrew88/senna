"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStorageEvents.domicileUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileUnregistered
    target = DomicileTarget()