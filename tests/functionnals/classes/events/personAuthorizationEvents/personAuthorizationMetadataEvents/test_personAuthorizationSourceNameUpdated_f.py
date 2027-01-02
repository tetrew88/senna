"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationMetadataEvents.personAuthorizationSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationSourceNameUpdated
    target = PersonAuthorizationTarget()
