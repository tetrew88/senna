"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessMetadataEvents.personAccessSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessSourceNameUpdated
    target = PersonAccessTarget()
