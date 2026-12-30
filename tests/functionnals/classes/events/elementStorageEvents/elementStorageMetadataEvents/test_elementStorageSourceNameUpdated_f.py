"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageMetadataEvents.elementStorageSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageSourceNameUpdated
    target = ElementStorageTarget()