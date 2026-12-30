"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageLifeCycleEvents.elementStorageCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageCreated
    target = ElementStorageTarget()