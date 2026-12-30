"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageMetadataEvents.elementStorageDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageDescriptionUpdated
    target = ElementStorageTarget()