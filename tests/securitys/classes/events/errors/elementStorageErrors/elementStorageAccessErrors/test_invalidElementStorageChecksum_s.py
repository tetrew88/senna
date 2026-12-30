"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageAccessErrors.invalidElementStorageChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidElementStorageChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidElementStorageChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidElementStorageChecksum
    target = ElementStorageTarget()