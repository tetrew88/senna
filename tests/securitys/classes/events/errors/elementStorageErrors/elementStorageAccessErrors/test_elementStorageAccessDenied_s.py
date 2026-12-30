"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageAccessErrors.elementStorageAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageAccessDenied
    target = ElementStorageTarget()