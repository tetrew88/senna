"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageAccessEvents.elementStorageChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageChecksumVerified
    target = ElementStorageTarget()