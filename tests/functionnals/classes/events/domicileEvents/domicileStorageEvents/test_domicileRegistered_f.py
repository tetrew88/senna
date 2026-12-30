"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStorageEvents.domicileRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileRegistered
    target = DomicileTarget()