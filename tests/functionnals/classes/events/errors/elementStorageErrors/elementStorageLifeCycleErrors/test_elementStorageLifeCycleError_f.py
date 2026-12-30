"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageLifeCycleErrors.elementStorageLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageLifeCycleError
    target = ElementStorageTarget()