"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageAccessEvents.elementStorageChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageChecksumVerified
    target = ElementStorageTarget()