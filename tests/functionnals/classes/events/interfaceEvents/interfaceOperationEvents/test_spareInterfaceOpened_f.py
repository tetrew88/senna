"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceOperationEvents.spareInterfaceOpened import *
from tests.commons.commonTargetEventTests_f import *

class Test_spareInterfaceOpened_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SpareInterfaceOpened

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SpareInterfaceOpened
    target = InterfaceTarget()
