"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageMetadataEvents.elementStorageIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageIdentityUpdated
    target = ElementStorageTarget()