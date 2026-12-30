"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageAccessErrors.invalidElementStorageChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidElementStorageChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidElementStorageChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidElementStorageChecksum
    target = ElementStorageTarget()