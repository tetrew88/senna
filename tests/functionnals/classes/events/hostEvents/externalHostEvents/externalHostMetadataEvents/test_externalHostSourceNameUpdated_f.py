"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostMetadataEvents.externalHostSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostSourceNameUpdated
    target = ExternalHostTarget()
