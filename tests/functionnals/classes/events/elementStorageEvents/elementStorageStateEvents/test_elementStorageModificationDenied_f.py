"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStateEvents.elementStorageModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageModificationDenied
    target = ElementStorageTarget()