"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageLifeCycleErrors.elementStorageLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageLifeCycleError
    target = ElementStorageTarget()