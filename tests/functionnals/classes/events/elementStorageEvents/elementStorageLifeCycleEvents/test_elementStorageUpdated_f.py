"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageLifeCycleEvents.elementStorageUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageUpdated
    target = ElementStorageTarget()