"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationMetadataEvents.applicationSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationSourceNameUpdated
    target = ApplicationTarget()
