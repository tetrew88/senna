"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageMetadataEvents.elementStorageDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageDescriptionUpdated
    target = ElementStorageTarget()