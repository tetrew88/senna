"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStateEvents.elementStorageStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageStateEvent
    target = ElementStorageTarget()