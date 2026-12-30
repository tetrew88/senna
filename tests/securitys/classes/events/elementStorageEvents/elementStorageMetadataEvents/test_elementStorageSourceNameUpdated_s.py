"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageMetadataEvents.elementStorageSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageSourceNameUpdated
    target = ElementStorageTarget()