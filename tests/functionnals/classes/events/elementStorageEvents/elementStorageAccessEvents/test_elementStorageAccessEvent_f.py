"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageAccessEvents.elementStorageAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageAccessEvent
    target = ElementStorageTarget()