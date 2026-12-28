"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationMetadataEvents.applicationSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationSourceNameUpdated
    target = ApplicationTarget()
