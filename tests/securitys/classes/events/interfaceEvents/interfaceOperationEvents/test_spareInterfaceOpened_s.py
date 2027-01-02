"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceOperationEvents.spareInterfaceOpened import *
from tests.commons.commonTargetEventTests_s import *

class Test_spareInterfaceOpened_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SpareInterfaceOpened

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SpareInterfaceOpened
    target = InterfaceTarget()
