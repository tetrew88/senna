"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageMetadataEvents.elementStorageExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageExtraDataUpdated
    target = ElementStorageTarget()