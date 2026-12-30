"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageLifeCycleErrors.elementStorageExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageExpiredError
    target = ElementStorageTarget()