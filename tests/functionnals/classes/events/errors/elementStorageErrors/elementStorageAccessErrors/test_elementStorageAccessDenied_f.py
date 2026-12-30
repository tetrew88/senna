"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageAccessErrors.elementStorageAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageAccessDenied
    target = ElementStorageTarget()