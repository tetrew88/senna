"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStateEvents.elementStorageActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageActivated
    target = ElementStorageTarget()