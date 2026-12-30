"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageMetadataEvents.elementStorageIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageIdentityUpdated
    target = ElementStorageTarget()